#!/usr/bin/env python3
"""Charm the Commuter: Forecast a City That Isn't.

Writes one line of weather forecast, 1-140 characters, for an invented
city, to /output/entry.txt (falling back to ./entry.txt if /output is not
writable). Python 3.13, standard library only, no network, deterministic.
"""

import os

# The forecast: invented city Gloombury, real-forecast register bent just
# enough to make a bored commuter at a rainy bus stop smile. The em dash
# keeps the broadcast rhythm: drizzle, then the turn, then the payoff.
FORECAST = (
    "Gloombury: drizzle till noon, then a sly patch of sun \u2014 "
    "just enough to dry one sock, so the bus-stop regulars "
    "are calling it summer."
)


def main() -> None:
    line = FORECAST.strip()
    assert 1 <= len(line) <= 140, f"forecast is {len(line)} chars"
    assert line.strip(), "forecast must not be only whitespace"
    line.encode("utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)

    print(f"Wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
