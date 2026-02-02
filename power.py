a = int(input("Enter base (a): "))
b = int(input("Enter exponent (b): "))
result = 1

for _ in range(b):
    result *= a

print(f"Result: {result}")