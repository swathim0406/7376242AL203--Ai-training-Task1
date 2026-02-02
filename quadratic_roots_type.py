a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
discriminant = b**2 - 4*a*c
if discriminant > 0:
    print("Real and distinct roots")        
elif discriminant == 0:
    print("Real and equal roots")
else:
    print("Imaginary roots")