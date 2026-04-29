"""
Generate either Heads or Tails, depending on the number chosen

Methodology
- Import random
- will be based on whole integer produced.
- Assign a value for the integer to print then
"""
import random

value = random.randint(1, 2)

if value == 1:
    print("Heads")
else:
    print("Tails")