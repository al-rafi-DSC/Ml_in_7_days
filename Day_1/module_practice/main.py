# 3 different ways to import the calculate_average function from calculator.py

import calculator
print(calculator.add(101, 202))

from calculator import subtract
print(subtract(202, 101))


import calculator as calc
print(calc.divide(202, 101))