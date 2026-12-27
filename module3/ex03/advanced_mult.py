#!/usr/bin/env python3
i = 0
while i <= 10:
	print(f"table of {i}:", end="")
	p = 0
	while p <= 10:
		print(f" {i*p}",end="")
		p += 1
	print()
	i += 1 
