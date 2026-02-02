n = int(input("Enter N: "))
largest = -1
second_largest = -1


n = abs(n)

if n == 0:
    largest = 0 

while n > 0:
    digit = n % 10
    
    if digit > largest:
        second_largest = largest
        largest = digit
    elif digit > second_largest and digit < largest:
        second_largest = digit
        
    n //= 10

print(f"Second largest digit: {second_largest}")