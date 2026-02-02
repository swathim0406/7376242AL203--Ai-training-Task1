units = int(input("Enter the number of units consumed: "))
if units <= 100:
    bill_amount = units * 5
elif units <= 200:
    bill_amount = (100 * 5) + (units - 100) * 7
else:
    bill_amount = (100 * 5) + (100 * 7) + (units - 200) * 10
print("Total electricity bill is:", bill_amount)