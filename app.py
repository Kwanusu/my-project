print("\n ----Demonstration Start: main.py ----")
print(f'main.py: The built in variable __name__ is set to: {__name__} \n')

import my_package.calc
from my_package.calc import hypotenuse


radius = 7

area = my_package.calc.circle_area(radius)
print(f'Area of a circle (r={radius}): {area}')

hyp_result = hypotenuse(7, 24)
print(f'Hypotenuse (a=7, b=24): {hyp_result}')