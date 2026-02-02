days = int(input("Enter the number of days: "))
years = days // 365
remaining_days_after_years = days % 365
months = remaining_days_after_years // 30   
remaining_days = remaining_days_after_years % 30
print(f"{years} years, {months} months and {remaining_days} days.")