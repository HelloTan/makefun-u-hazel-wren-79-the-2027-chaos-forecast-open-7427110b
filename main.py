#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line entry.

Prints a single forecast line (at most 140 characters) about how chaotic
the 2027 economic crisis will be, and writes it to /output/entry.txt,
the path the grader reads. The output is fully deterministic: the same
line, byte for byte, on every run.
"""

from pathlib import Path

FORECAST = "April 2027: a dad trades his wedding ring for a $46 birthday cake, and his little girl asks, 'Daddy, why is the cake crying?'"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = FORECAST.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"forecast line is {len(line)} characters, must be 1-140")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise ValueError("written entry does not match the forecast line")
    print(line)


if __name__ == "__main__":
    main()
