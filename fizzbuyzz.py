while True:
    user = int(input("Please input number here: "))

    if user % 3 == 0 and user % 5 == 0:
        userl = input("Enter the key word: ")
        if userl == "fizzbuzz":
            print("Success")
        else:
            print("Fail, please restart from 0")

    if user % 3 == 0:
        user2 = input("Please enter the key word: ")
        if user2 == "fizz":
            print("Success please continue")
        else:
            print("Fail, please restart from 0")

    if user % 5 == 0:
        user3 = input("Please enter the keyword: ")
        if user3 == "buzz":
            print("Success")
        else:
            print("Fail, please restart from 0")

    if user % 3 != 0 and user % 5 != 0:
        print("continue")
