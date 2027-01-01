security_code = int(input("Enter a Security code : "))
if security_code == 5566:
    department = input("Enter your department : ")
    if department.lower() == "finance":
        access_level = int(input("Enter your access level : "))
        if access_level >= 5:
            print("Access Granted : Welcome to the meeting room:")
        else:
            print("insufficient access level")
    else:
        print("Access denied : department not allowed")
else:
    print("Invalid scurity code")        