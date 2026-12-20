#!/usr/bin/env python3

number = 0
while number <= 10:
    print(f"Table of {number}:", end ="")

    i = 0
    while i <= 10:
        print(f" {number * i}", end="")
        i += 1
    print()
    number += 1
