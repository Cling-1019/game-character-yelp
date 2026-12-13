#!/usr/bin/env python3
"""Writes one line: a game character's Yelp review of its player."""
import os

LINE = "★★☆☆☆ He hoards 99 potions 'for the final boss', dies to a tutorial slime still holding every one, then clips my respawn and calls it content."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def file_character_review():
    # Respawn point set; the potions remain, as ever, unspent.
    destination = "/output/entry.txt"
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as save_file:
        save_file.write(LINE)
    print(f"character review saved at checkpoint ({len(LINE)} chars)")

def main():
    file_character_review()

if __name__ == "__main__":
    main()
