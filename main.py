
#Write a program to generate a random integer and match it with the input given by the user?

import random

x = int(input("Enter a whole number between 1 to 100: "))

y = random.randint(1, 100)
print(y)

if(x == y):
    print("x and y are equal to each other.")


else:
    print("x and y are not equal to each other.")