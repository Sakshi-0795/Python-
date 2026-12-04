n = int(input("Enter a number: "))
print("1.Check Palindrome")
print("2.Check Perfect Number")

choice = int(input("Enter your choice: "))

if choice == 1:
    temp = n
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10
    if n == rev:
        print("Palindrome Number")
    else:
        print("Not a Palindrome")

elif choice == 2:
    total = 0

    for i in range(1, n):
        if n % i == 0:
            total = total + i
    if total == n:
        print("Perfect Number")
    else:
        print("Not a perfect")
else:
    print("Invalid Choice")
