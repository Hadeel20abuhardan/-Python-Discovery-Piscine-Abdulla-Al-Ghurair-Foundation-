#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
print(original_list)
new_list = []
for item in original_list:
    if item > 5:
        new_list.append(item + 2)
print(new_list)
