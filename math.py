#1
import math
n = int(input("Degree: "))
print(math.radians(n)) #0.2617993877991494

#2
h = int(input("Height: "))
fv = int(input("Base1: "))
sv = int(input("Base2: "))
print(((fv + sv)/2) * h)

#3
s = int(input("Sides: "))
l = int(input("Length: "))
area = (s * l * l) / (4 * math.tan(math.pi / s))
print(round(area))


#4
l = int(input("length: "))
h = int(input("height: "))
print(l*h)