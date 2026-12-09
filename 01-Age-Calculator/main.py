print('''
========================================
     🎂 WELCOME TO AGE CALCULATOR 🎂
========================================
       Let's find out your age!
''')
name = input("Hello! What's your name? ")
birth_year = int(input("Enter your birth year: "))
current_year = 2076
age = current_year - birth_year

print("========================================")
print(f"       HELLO, {name.upper()}! 👋")
print("========================================")
print(f"Your Birth Year   : {birth_year}")
print(f"Current Year      : {current_year}")
print("----------------------------------------")
print(f"🎉 Your Approximate Age is: {age} Years!")

print('\nLife is not about counting years, but making every year count!')
print("----------------------------------------")
print("Thank you for using my Age Calculator!")
print("Keep smiling and keep learning! 💻")
print("----------------------------------------")
