shape = input("Enter the shape (rectangle/circle): ").strip().lower()
if shape == "rectangle":
    length = float(input("Enter the length of the rectangle: "))
    breadth = float(input("Enter the breadth of the rectangle: "))
    area = length * breadth
    perimeter = 2 * (length + breadth)
    print(f"Area of the rectangle: {area}")
    print(f"Perimeter of the rectangle: {perimeter}")
elif shape == "circle":
    radius = float(input("Enter the radius of the circle: "))
    area = 3.14 * radius ** 2
    perimeter = 2 * 3.14 * radius
    print(f"Area of the circle: {area}")
    print(f"Circumference of the circle: {perimeter}")
else:
    print("Invalid shape entered.")