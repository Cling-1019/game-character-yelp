#!/usr/bin/env python3
"""Writes one line: a game character's Yelp review of its player."""
import os

LINE = "★★☆☆☆ He hoards 99 potions 'for the final boss', dies to a tutorial slime still holding every one, then clips my respawn and calls it content."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
