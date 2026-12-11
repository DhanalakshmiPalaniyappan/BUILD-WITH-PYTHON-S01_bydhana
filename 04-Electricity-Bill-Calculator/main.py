print(" Electricity Bill Calculator ")
name = input("Dear customer ,kindly enter your name :")
pmr =float(input("Enter your previous meter reading"))
cmr=float(input("Enter your current meter reading:"))
if cmr<pmr:
  print("Invalid meter reading!")
else:
  units_consumed = cmr - pmr
  
cost_per_unit =float(input("Enter cost per unit"))
total= round((units_consumed * cost_per_unit),2)

print("________________________________________________")
print(f"\n ********** Welcome to EBC {name} **********")
print(f"\n -> Previous Meter Reading:{pmr}")
print(f" -> Current Meter Reading:{cmr}")
print(f" -> Cost per unit :₹{cost_per_unit}")
print(f" -> Units Consumed :{units_consumed}")
print(f" -> Total Bill :₹{total}")
print("________________________________________________")




