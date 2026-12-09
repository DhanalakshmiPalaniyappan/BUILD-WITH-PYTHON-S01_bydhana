print("$$$$$$-----Welcome to Shopzeee Bill Calci-----$$$$$$")
pname=input("Enter your product name:")
pprice=float(input("Enter your product price per product:"))
pquan=int(input("Enter your product quantity:"))
total = pprice*pquan
#print("Your Total Bill amount is: Rs.",round(total,3))
coupon = float(input("Enter coupon amt :"))
discount= total * (coupon/100)
disc_app= total-discount
#print("Your Final Billamount is : Rs.",round(disc_app,2))

print("-------------------Shopzeee Bill Calci-------------------")

print(f"\n Your Product is: {pname}")
print(f"\n Original Bill: Rs. {total:.2f}")
print(f"\n Discount: Rs. {discount:.2f}")
print(f"\n Final Bill: Rs. {disc_app:.2f}")

print("\n-------------------THANK YOU----------------------")
