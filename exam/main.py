from graphics.rectangle import area, perimeter

l = 10
b = 5

print("rectangle area:", area(l, b))
print("rectangle perimeter:", perimeter(l, b))

 
import graphics.circle
 
r = 7
 
print(" circle area:", graphics.circle.area(r))
print("circle perimeter:", graphics.circle.perimeter(r))
 
import graphics.threed.cuboid as c
 
l = 4
b = 3
h = 2
 
print("cuboid area:", c.area(l, b, h))
print("cuboid perimeter:", c.perimeter(l, b, h))
 
from graphics.threed.spher import area as k_area
from graphics.threed.spher import perimeter as k_perimeter
 
r = 5
 
print("spher area:", k_area(r))
print(" spher perimeter:", k_perimeter(r))
 
