#!/usr/bin/env python3

import sys

def downcase_it(text):
    text = text.lower()
    return text

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for item in sys.argv[1:]:
            print(downcase_it(item))
    else:
        print("none")
