# This is the way we use when we do not have the packages inside __init__.py file
"""from calculations import basic
print(basic.add(101, 202))

from calculations import basic
print(basic.subtract(101, 202))


from calculations import advanced as adv
print(adv.divide(202, 101))


from calculations import advanced as adv
print(adv.multiply(202, 101)) """

# This is the way we use when we have the packages inside __init__.py file
from Day_1.package_practice.calculations import add, subtract, multiply, divide

print(add(101, 202))
print(subtract(101, 202))
print(divide(202, 101))
print(multiply(202, 101))



