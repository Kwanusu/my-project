from . import utils # relative import/importing a module from the same package
from utils import * # imports everything 
pi = 3.14159

def circle_area(radius):
    """Calculates area of a circle"""
    print("Executing circle_area....")
    return pi * radius**2

def hypotenuse(side_a, side_b):
    """Calculates the hypotenuse using pythagoras theorem (a^2 + b^2)"""
    print("Executing hypotenuse....")
    return (side_a**2 + side_b**2)**0.5 

def rect_area():
    pass

def sqr_area():
    pass