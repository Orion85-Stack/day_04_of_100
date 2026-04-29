"""
1. Ask user for user input
2. Get Ascii art
3. Input from user : 0 = Rock, 1 = Paper, 2 = Scissors

"""
import random

user_number = int(input("Choose 0 for Rock, 1 for Paper, 2 for Scissors: "))
computer_number = random.randint(0,2)

print(user_number)
print(computer_number)