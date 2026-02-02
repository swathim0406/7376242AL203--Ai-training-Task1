n = int(input("Enter N: "))
sum_digits = sum(int(d) for d in str(n))

if n % sum_digits == 0:
    print(f"{n} is a Harshad Number")
else:
    print(f"{n} is Not a Harshad Number")