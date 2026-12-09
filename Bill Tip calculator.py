print("Welcome to Tip Calculator")
total=float(input("Enter your bill:$ "))
tips=int(input("How much tip would you like to give 10 , 12 0r 15? "))
split=int(input(" How many people to split the bill?"))
tip= tips/100
print(tip)
total_with_tip = total+ total*tip
print(total_with_tip)
person=total_with_tip/split
print(person)
print("Each person should pay",round(person,2))

# each person= totalbill + tips  / split
# ex:
# ( 150*0.1 =15 , because 10 tips s0 10/100 =0.1 )
# 150 + 15 = 165 / 5 persons  = $ 33 .0
