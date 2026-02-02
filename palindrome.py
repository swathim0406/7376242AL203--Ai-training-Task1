num = int(input("Enter a number: "))
original_num = num
reverse_digit = 0
while num > 0:
    digit = num % 10
    reverse_digit = reverse_digit * 10 + digit
    num //= 10
print("Reversed number:", reverse_digit)
if original_num == reverse_digit:
    print( "Palindrome")
else:
    print( "Not Palindrome")