balance = float(input("Enter your account balance : "))
withdrawal = float(input("Enter the withdrawal amount : "))


if withdrawal <= 0:
    print("Withdrawal rejected. Invalid withdrawal amount.")
elif withdrawal % 100 != 0:
    print("Withdrawal rejected. Withdrawal amount must be in multiples of 100.")
elif withdrawal > balance:
    print("Withdrawal rejected. Insufficient balance.")
elif (balance - withdrawal) <= 500:
    print("Withdrawal rejected. Minimum balance of 500 must be maintained after withdrawal.")
else:
    balance -= withdrawal
    print("Withdrawal successful. New balance is:", balance)