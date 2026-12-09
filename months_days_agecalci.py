print(" \t\t\t# Calculate your age in months and days #")
name=str(input("Dear user enter your name :\n"))
age=int(input("Enter your age :\n"))
months = age * 12
days = age * 365
#print((name)," ,You have lived approximately",(days),"days")
#print((name)," ,Your age in months ",(months))

print(f"\nWelcome to age calulator {name}!")
print(f"Your age in months: {months}")
print(f"You have lived approximately {days} days.")
