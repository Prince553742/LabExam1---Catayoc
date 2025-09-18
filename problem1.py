import math

x = int(input("Enter a Value for  X: "))
y = int(input("Enter a Value for Y: "))
print(f"The LCM of {x} and {y} is: {x*y // math.gcd(x,y)}")