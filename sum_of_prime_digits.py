n = input("Enter N: ")
primes = "2357"
total_sum = 0

for digit in n:
    if digit in primes:
        total_sum += int(digit)

print(f"Sum of prime digits: {total_sum}")