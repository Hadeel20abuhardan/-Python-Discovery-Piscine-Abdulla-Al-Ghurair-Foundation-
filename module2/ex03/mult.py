#!/usr/bin/env python3

print("Enter the first number:")
a = int(input())
print("Enter the second number:")
b = int(input())
c = a * b 
print(f"{a} x {b} = {a * b}")

if c > 0:
    print("The result is positive.")
elif c < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")

