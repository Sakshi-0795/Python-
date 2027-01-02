#Online shopping disscount
coupon_code = (input("Enter a coupon code : "))
if coupon_code == "SAVE50":
    shopping_amount = int(input("Enter a Shopping Amount : "))
    if shopping_amount >= 2000:
        print("Cogratulations!!! 50% Disscount is applied")
    else:
        print("Minimum shopping amount more shopping  required for disscount")
else:
    print("Invalid coupon code")