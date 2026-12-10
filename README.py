name=input("enter your name:")
p=float(input("enter principle amount:"))
r=float(input("enter rate of interest:"))
t=float(input("enter time:"))
ci=(p*(1+r/100)**t)-p                                                                                                                     
print(" compound interest=",ci)
print("total amount to be paid is:",p+ci)
