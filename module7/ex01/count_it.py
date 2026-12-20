#!/usr/bin/env python3

import sys

if len(sys.argv) > 1 :
    keyword = sys.argv[1:]
    print(f"parameters: {len(keyword)}")
    for item in keyword:
        print(f"{item}: {len(item)}")
else:
    print("none")
