"""Emit the supply-shock wafer call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "memory prices rose 322% as AI ate the supply; "
    "Bitcoin ate no wafer."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # AI ate supply, no wafer.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
