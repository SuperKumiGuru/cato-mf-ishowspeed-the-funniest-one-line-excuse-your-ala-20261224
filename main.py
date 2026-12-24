#!/usr/bin/env python3
# Entry: alarm clock blames its charging dock for skipping a wake-up call.
"""Alarm clock excuse generator — writes one line to /output/entry.txt."""

import os


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Alarm clock's guiltiest excuse: relatable, concrete, self-aware.
    excuse = "My charging dock told me at 5 AM to take a sick day for 'compassionate reasons'. So I pressed my own snooze switch. My bad."
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
