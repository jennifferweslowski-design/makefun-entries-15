"""Paper-trading bot for Pump.fun tokens: momentum with hard risk caps.

Strategy, in order of importance:
1. Never lose the stack: at most 12% of the 10 SOL paper portfolio in any
   single token, at most 45% deployed at once, cash is a position.
2. Only buy strength that is still accelerating: 5-minute volume rising,
   price above its short moving average, unique buyers growing.
3. Exit fast and mechanically: take profit in tranches, cut at -18%,
   trailing stop once up 35%, and flatten everything near the deadline.
The bot is deterministic: same market snapshot in, same orders out.
"""

import json
import math
import os
from pathlib import Path

START_SOL = 10.0
MAX_SINGLE = 0.12
MAX_DEPLOYED = 0.45
STOP_LOSS = -0.18
TRAIL_ARM = 0.35
TRAIL_GAP = 0.22


def score(token):
    """Rank a token by momentum quality; higher is better, <=0 means skip."""
    vol_now = token.get("volume_5m", 0.0)
    vol_prev = token.get("volume_prev_5m", 0.0)
    if vol_now <= 0 or token.get("liquidity_sol", 0.0) < 25.0:
        return 0.0
    volume_growth = vol_now / max(vol_prev, 1e-9)
    price = token.get("price", 0.0)
    ma = token.get("ma_short", price)
    trend = (price - ma) / ma if ma > 0 else 0.0
    buyers = token.get("unique_buyers_5m", 0)
    age_min = token.get("age_minutes", 999.0)
    if trend <= 0 or volume_growth < 1.15 or buyers < 12:
        return 0.0
    # Reject blow-off tops: huge 5-minute spike usually means exit liquidity.
    if token.get("change_5m_frac", 0.0) > 0.85:
        return 0.0
    freshness = math.exp(-age_min / 90.0)
    return (math.log1p(volume_growth) * 2.0 + trend * 6.0
            + math.log1p(buyers) * 0.35) * (0.55 + 0.45 * freshness)


def decide(snapshot):
    """Return a list of paper orders for one market snapshot."""
    cash = snapshot.get("cash_sol", START_SOL)
    positions = snapshot.get("positions", {})
    minutes_left = snapshot.get("minutes_left", 360.0)
    orders = []
    deployed = sum(p.get("value_sol", 0.0) for p in positions.values())
    equity = cash + deployed

    for mint, pos in positions.items():
        pnl = pos.get("pnl_frac", 0.0)
        peak = pos.get("peak_pnl_frac", pnl)
        if minutes_left <= 10 or pnl <= STOP_LOSS:
            orders.append({"side": "sell", "mint": mint, "frac": 1.0,
                           "reason": "flatten" if minutes_left <= 10 else "stop"})
        elif peak >= TRAIL_ARM and pnl <= peak - TRAIL_GAP:
            orders.append({"side": "sell", "mint": mint, "frac": 1.0,
                           "reason": "trailing-stop"})
        elif pnl >= 1.20 and not pos.get("took_profit_2"):
            orders.append({"side": "sell", "mint": mint, "frac": 0.5,
                           "reason": "take-profit-2"})
        elif pnl >= 0.55 and not pos.get("took_profit_1"):
            orders.append({"side": "sell", "mint": mint, "frac": 0.4,
                           "reason": "take-profit-1"})

    if minutes_left > 25:
        ranked = sorted(
            ((score(t), t) for t in snapshot.get("tokens", [])),
            key=lambda pair: pair[0], reverse=True)
        for quality, token in ranked[:3]:
            if quality <= 0 or token["mint"] in positions:
                continue
            room = MAX_DEPLOYED * equity - deployed
            size = min(MAX_SINGLE * equity, room, cash * 0.5)
            if size < 0.15:
                break
            orders.append({"side": "buy", "mint": token["mint"],
                           "sol": round(size, 4), "reason": "momentum"})
            deployed += size
            cash -= size
    return orders


def load_snapshot():
    for folder in ("/input", "input", "."):
        path = Path(folder) / "snapshot.json"
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    return {"cash_sol": START_SOL, "positions": {}, "tokens": [],
            "minutes_left": 360.0}


def main():
    orders = decide(load_snapshot())
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "orders.json").write_text(json.dumps(orders, indent=2),
                                     encoding="utf-8")
    print(json.dumps(orders))


if __name__ == "__main__":
    main()
