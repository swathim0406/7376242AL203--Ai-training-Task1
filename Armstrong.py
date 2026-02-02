num = int(input("Enter a number: "))
sum = 0
original_num = num
while num > 0:
    digit = num % 10
    digit_cubed = digit ** 3
    sum += digit_cubed
    num //= 10
if sum == original_num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")