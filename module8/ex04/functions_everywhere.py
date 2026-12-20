#!/usr/bin/env python3

import sys

def shrink(text):
   print(text[0:8])

def enlarge(text):
    missing = 8 - len(text)
    text = text + "Z" * missing
    print(text)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for item in sys.argv[1:]:
            if len(item) > 8:
                shrink(item)
            elif len(item) < 8:
                enlarge(item)
            else:
                print(item)
    else:
        print("none")
