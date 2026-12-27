#!/usr/bin/env python3
num1 = int(input("Enter first number:\n"))
num2 = int(input("Enter seconed number:\n"))
result = num1 * num2
print(f"{num1} x {num2} = {result}")
if result > 0:
	print("The result positive")
elif result < 0: 
	print("The result is neg")
else:
	print("The result is non-neg")

