import math

n = int(input("Enter N: "))
temp = n
total_sum = 0

while temp > 0:
    digit = temp % 10
    total_sum += math.factorial(digit)
    temp //= 10

print("Strong Number" if total_sum == n else "Not a Strong Number")