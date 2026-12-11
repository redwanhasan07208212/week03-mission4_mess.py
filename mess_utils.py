def add_meal(members, name, meals):
    members[name]["meals"] += meals


def add_deposit(members, name, amount):
    members[name]["deposit"] += amount


def add_bazar(bazar_list, date_str, name, amount):
    bazar_list.append((date_str, name, amount))


def meal_rate(members, bazar_list):
    total_meals = sum(m["meals"] for m in members.values())
    if total_meals == 0:
        return 0
    total_bazar = sum(item[2] for item in bazar_list)
    return total_bazar / total_meals


def report(members, bazar_list, today):
    total_meals = sum(m["meals"] for m in members.values())
    if total_meals == 0:
        print("No meals have been added yet.")
        return

    rate = meal_rate(members, bazar_list)
    total_bazar = sum(item[2] for item in bazar_list)
    total_deposit = sum(m["deposit"] for m in members.values())

    print(f"\nDate: {today}")
    print(f"Total Bazar: ৳{total_bazar:,} | Meal Rate: ৳{rate:.2f}")

    for name, info in members.items():
        cost = info["meals"] * rate
        balance = info["deposit"] - cost
        if balance >= 0:
            print(f"{name}: Cost ৳{cost:,.0f} -> Gets back ৳{balance:,.0f}")
        else:
            print(f"{name}: Cost ৳{cost:,.0f} -> Owes ৳{abs(balance):,.0f}")

    print(f"Remaining in mess fund: ৳{total_deposit - total_bazar:,.0f}")

    # Bonus:
    if bazar_list:
        totals = {}
        for _, person, amount in bazar_list:
            totals[person] = totals.get(person, 0) + amount
        top_person = max(totals, key=totals.get)
        print(f"Highest bazar spender: {top_person} (৳{totals[top_person]:,})")