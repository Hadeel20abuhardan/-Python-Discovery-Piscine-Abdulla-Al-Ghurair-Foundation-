#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    keyword = sys.argv[1:]
    for item in keyword:
        if not item.endswith("ism"):
            print(item + "ism")
else:
    print("none")
