x = int(input("Bill: "))

if x>=5000:
    print("Discount applied!")
    print(f"Pay: Rs {x*0.90:,.2f}")
else:
    print("No Discount")
    print(f"Pay: Rs {x:,.2f}")