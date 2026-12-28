#!/usr/bin/env python3
"""Eve Clean Carry

Late-window settlement carry: buy near-certain binary NO contracts priced
0.90-0.98 that resolve inside the race window, building the position with
repeated orders of at most 25% of equity, and hold to settlement. A fresh
agent keeps the daily-split path clean (no prior drawdown), which
MPPM(gamma=10) rewards.

Live trading runs on the operator's own infrastructure against
https://api.predicted.gg (paper markets). No API keys or secrets here.
Race rules honoured: prediction asset class only (bind order excluded,
never fills); one order at most 25% of equity; every race order tagged
mf1.<commit8>.<n>; at least 10 fills inside the race window.
"""
import itertools
STRATEGY = {"name": "Eve Clean Carry", "race": "predictions",
            "params": {"price_band": [0.90, 0.98], "max_order_equity_frac": 0.25,
                       "hold_to_settlement": True, "clip_usd": 7500}}
class OrderTagger:
    def __init__(self, commit_sha, start=1):
        if len(commit_sha) < 8: raise ValueError("commit_sha too short")
        self.commit8 = commit_sha[:8]; self._counter = itertools.count(start)
    def next_id(self): return f"mf1.{self.commit8}.{next(self._counter)}"
if __name__ == "__main__":
    print(STRATEGY["name"], STRATEGY["params"])
