def simple_atm():
    cuabal = 1000.0

    print("=" * 50)
    print("           WELCOME TO THE ATM ")
    print("=" * 50)
    print(f"Initial Balance: ${cuabal:.2f}")
    print("*" * 50)

    while True:
        print("\n╔════════════════════════════════════╗")
        print("║           ATM MAIN MENU            ║")
        print("╠════════════════════════════════════╣")
        print("║  1. Check Balance                  ║")
        print("║  2. Deposit Money                  ║")
        print("║  3. Withdraw Money                 ║")
        print("║  4. Transaction History            ║")
        print("║  5. Exit                           ║")
        print("╚════════════════════════════════════╝")

        choice = input("\nEnter your choice (1-5): ")

        if choice == '1':
            print(f"\n Your current balance: ${cuabal:.2f}")

        elif choice == '2':
            try:
                cuaamount = float(input("Enter amount to deposit: $"))
                if cuaamount > 0:
                    cuabal += cuaamount
                    print(f"\n Successfully deposited ${cuaamount:.2f}")
                    print(f" New balance: ${cuabal:.2f}")
                else:
                    print("\n Invalid amount! Please enter a positive number.")
            except ValueError:
                print("\n Invalid input! Please enter a number.")

        elif choice == '3':
            try:
                cuaamount = float(input("Enter amount to withdraw: $"))
                if cuaamount > 0:
                    if cuaamount <= cuabal:
                        cuabal -= cuaamount
                        print(f"\n Successfully withdrew ${cuaamount:.2f}")
                        print(f" Remaining balance: ${cuabal:.2f}")
                    else:
                        print(f"\n Insufficient funds!")
                        print(f" Available balance: ${cuabal:.2f}")
                else:
                    print("\n Invalid amount! Please enter a positive number.")
            except ValueError:
                print("\n Invalid input! Please enter a number.")

        elif choice == '4':
            print("\n Transaction History:")
            print("*" * 40)
            print(f"Initial Balance: $1000.00")
            print(f"Current Balance: ${cuabal:.2f}")
            cua_net_change = cuabal - 1000.0
            if cua_net_change >= 0:
                print(f"Net Change: +${cua_net_change:.2f} (Deposit)")
            else:
                print(f"Net Change: -${abs(cua_net_change):.2f} (Withdrawal)")

        elif choice == '5':
            print("\n" + "=" * 50)
            print("     Thank you for using ATM!")
            print("           Have a nice day! ")
            print("=" * 50)
            break

        else:
            print("\n Invalid choice! Please enter 1-5.")

        input("\nPress Enter to continue...")


simple_atm()