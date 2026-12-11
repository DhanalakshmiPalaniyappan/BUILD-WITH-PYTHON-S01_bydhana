print(" \t\t\t# Calculate your age in months and days #")
name=str(input("Dear user enter your name :\n"))
age=int(input("Enter your age :\n"))
if age < 0:
    print("Invalid age! Please enter a positive age.")
else:
months = age * 12
days = age * 365.35

print(f"\nWelcome to age calulator {name}!")
print(f"Your age in months: {months}")
print(f"You have lived approximately {days} days.")

