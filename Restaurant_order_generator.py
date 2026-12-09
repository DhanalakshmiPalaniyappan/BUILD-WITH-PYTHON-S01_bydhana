print("*** Restaurant Order Generator ***")

name = input("Dear customer, what's your name? ")

food = input("Give your order please: ")

price = float(input("Enter the price of " + food + ": "))

q = int(input("Enter your quantity of " + food + ": "))

total = price * q

print("Dear", name)
print("You have ordered", q, food)
print("Your total bill amount is ₹", total)
print("Thank you for ordering!")
