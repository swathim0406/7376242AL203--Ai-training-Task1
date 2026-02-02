n = int(input("Enter N: "))
d = int(input("Enter digit D: "))
count = 0


if n == 0 and d == 0:
    count = 1
else:
    n = abs(n) 
    while n > 0:
        if n % 10 == d:
            count += 1
        n //= 10

print(f"Occurrence of {d}: {count}")