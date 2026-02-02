character = input("Enter a character: ")
alphabets = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
if character in alphabets:
    print("Alphabet")
elif character in numbers:
    print("Digit")
else:
    print("Special Character")