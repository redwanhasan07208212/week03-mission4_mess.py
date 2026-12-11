import datetime
import mess_utils


def ask_name(members, prompt="Member name: "):
    while True:
        name = input(prompt).strip()
        if name in members:
            return name
        print("No one with this name is in the mess.")


def ask_positive(prompt):
    while True:
        num = float(input(prompt))
        if num > 0:
            return num
        print("Must be greater than 0. Try again.")


members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}
bazar_list = []

while True:
    print("\n1. Add Meal\n2. Add Deposit\n3. Add Bazar\n4. Monthly Report\n5. Exit")
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        name = ask_name(members)
        meals = int(ask_positive("Meals: "))
        mess_utils.add_meal(members, name, meals)

    elif choice == "2":
        name = ask_name(members)
        amount = ask_positive("Deposit amount: ")
        mess_utils.add_deposit(members, name, amount)

    elif choice == "3":
        date_str = input("Date (e.g. 1 Dec): ").strip()
        name = ask_name(members, "Who did bazar: ")
        amount = ask_positive("Bazar amount: ")
        mess_utils.add_bazar(bazar_list, date_str, name, amount)

    elif choice == "4":
        today = datetime.date.today().strftime("%d %b %Y")
        mess_utils.report(members, bazar_list, today)

    elif choice == "5":
        break

    else:
        print("Invalid choice.")