# Python Exam work

import math # It helps with the math
import random # Randomizes the numbers
import operator # The operations that is used

print(2+2+2)
print(2 + 2 + 2)

print(0/10)

print(random.randrange(0,255))

def generate_equation(): # Shows the signs that can be used
    operations = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
    }

num1 = random.randint(0, 255)
num2 = random.randint(0, 255)
