#ATM

correct_username = "hema"
correct_pin = "1234"
balance = 10000
for i in range(3):
    username = input("Enter Username: ")
    if username == correct_username:
        print("Username Correct!")
        break
    else:
        print(f"Wrong Username! {2-i} attempts left")
else:
    print("Thank you")
    exit()
for i in range(3):
    pin = input("Enter PIN: ")
    if pin == correct_pin:
        print("Login Successful!")
        break
    else:
        print(f"Wrong PIN! {2-i} attempts left")
else:
    print("Thank you")
    exit()
while True:
    print("\n--- MENU ---")
    print("1. Withdraw")
    print("2. Deposite")
    print("3. Balance Check")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        amt = int(input("Enter Withdraw Amount: "))
        if amt <= balance:
            balance = balance - amt
            print(f"\nName: {username}")
            print(f"Withdraw: {amt}")
            print(f"Current Balance: {balance}")
        else:
            print("Insufficient Balance!")

    elif choice == "2":
        amt = int(input("Enter Deposite Amount: "))
        balance = balance + amt
        print(f"\nName: {username}")
        print(f"Deposite: {amt}")
        print(f"Current Balance: {balance}")

    elif choice == "3":
        print(f"\nName: {username}")
        print(f"Current Balance: {balance}")

    elif choice == "4":
        print("Thank you")
        break

    else:
        print("Invalid Choice! 1-4 kulla kudunga")
