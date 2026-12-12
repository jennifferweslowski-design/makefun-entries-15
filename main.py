"""Six-hour paper sprint bot: buy breakouts, sell into strength, keep cash.

Replay trading rewards survival plus a few fat winners, so this bot is
deliberately boring: it waits for a token to prove demand (rising volume,
more buyers than sellers, price holding above its launch range), sizes in
small, and lets mechanical exits do the work. Most of the portfolio stays
in cash unless the market is genuinely offering something.
"""

import json
import os
from pathlib import Path

BANKROLL = 10.0
POSITION_CAP = 0.10
DEPLOY_CAP = 0.40


def demand(token):
    buys = token.get("buys_5m", 0)
    sells = token.get("sells_5m", 0)
    if buys + sells < 30 or token.get("liquidity_sol", 0) < 30:
        return 0.0
    pressure = buys / max(sells, 1)
    breakout = token.get("price", 0) / max(token.get("range_high", 1e-12), 1e-12)
    volume = token.get("volume_5m", 0) / max(token.get("volume_prev_5m", 1e-9), 1e-9)
    if pressure < 1.6 or breakout < 0.98 or volume < 1.25:
        return 0.0
    # A token already up several multiples in minutes is someone else's exit.
    if token.get("change_15m_frac", 0.0) > 1.5:
        return 0.0
    return pressure + (breakout - 1.0) * 8.0 + min(volume, 4.0)


def plan(state):
    cash = state.get("cash_sol", BANKROLL)
    held = state.get("positions", {})
    left = state.get("minutes_left", 360)
    equity = cash + sum(p.get("value_sol", 0) for p in held.values())
    orders = []

    for mint, pos in held.items():
        gain = pos.get("pnl_frac", 0.0)
        if left <= 8 or gain <= -0.15:
            orders.append({"side": "sell", "mint": mint, "frac": 1.0})
        elif gain >= 0.80:
            orders.append({"side": "sell", "mint": mint, "frac": 0.6})
        elif gain >= 0.40 and not pos.get("trimmed"):
            orders.append({"side": "sell", "mint": mint, "frac": 0.35})

    if left > 30:
        deployed = equity - cash
        candidates = sorted(state.get("tokens", []),
                            key=demand, reverse=True)
        for token in candidates[:2]:
            if demand(token) <= 0 or token["mint"] in held:
                continue
            size = min(POSITION_CAP * equity,
                       DEPLOY_CAP * equity - deployed, cash * 0.4)
            if size < 0.1:
                break
            orders.append({"side": "buy", "mint": token["mint"],
                           "sol": round(size, 4)})
            deployed += size
            cash -= size
    return orders


def read_state():
    for candidate in (Path("/input/state.json"), Path("state.json")):
        if candidate.exists():
            return json.loads(candidate.read_text(encoding="utf-8"))
    return {"cash_sol": BANKROLL, "positions": {}, "tokens": []}


def main():
    orders = plan(read_state())
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "orders.json").write_text(json.dumps(orders, indent=2),
                                     encoding="utf-8")
    print(json.dumps(orders))


if __name__ == "__main__":
    main()
