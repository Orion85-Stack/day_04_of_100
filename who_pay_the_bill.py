"""
Look through list, write code on list to print random name from list
"""
import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

index = random.randint(0, len(friends)-1)
rand_name = random.choice(friends)  # this lets you pick an random item from a list

print(friends[index])
print(rand_name)