a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
sum = a + b
product = a * b
if sum > product:
    print("Sum is greater than product")
elif product > sum:
    print("Product is greater than sum")
else:
    print("Sum and product are equal")