# 🍛 Mess Meal & Expense Manager (Python)

A Python program that automates the monthly meal, deposit, and bazar (grocery) calculations for a shared mess. It settles end-of-the-month debates in seconds by calculating the exact meal rate, individual costs, who gets a refund, and who owes money.

> Python Mission 4 of my course. Practices nested dictionaries, lists of tuples, `while` loops for interactive menus, input validation, `datetime`, and writing reusable modules.

---

## 🎯 The Problem

Living in a mess always brings end-of-month calculation headaches. Keeping track of daily meals, deposited funds, and shared grocery expenses manually often leads to confusion and arguments. At the end of the month, members need to know:

- 🍽️ How many meals were eaten in total, and what is the **meal rate**?
- 🛒 How much was spent on **bazar** (groceries) in total?
- 💸 Who gets a **refund** and who needs to **pay extra**?
- 💰 How much money is left in the **mess fund**?
- 🏆 Who spent the most on bazar?

---

## ✨ Features

- 📋 **Interactive menu loop**: add meals, add deposits, record bazar expenses, and view reports anytime
- 🍽️ **Meal tracking**: records each member's meal count inside a nested dictionary
- 💵 **Deposit & bazar tracking**: stores deposits per member and bazar entries as tuples `(date, member, amount)`
- 🧮 **Automatic meal rate**: calculates `total bazar ÷ total meals` without printing inside the calculation function
- 📅 **Date-stamped report**: uses `datetime` to display today's date at the top of the report
- 🛡️ **Input validation**:
  - Rejects names not registered in the mess
  - Re-prompts if `0` or negative numbers are entered
  - Prevents zero-division crashes if a report is requested before any meals are added
- ⭐ **Bonus:** highlights the member who spent the most money on bazar and organizes calculation functions into a separate module (`mess_utils.py`)

---

## 🧮 Calculation Rules

| Metric             | Formula                                                        |
| ------------------ | -------------------------------------------------------------- |
| Meal Rate          | `Total Bazar ÷ Total Meals`                                    |
| Member Cost        | `Member Meals × Meal Rate`                                     |
| Member Balance     | `Member Deposit − Member Cost`                                 |
| Settlement Status  | Positive balance → **Gets refund** \| Negative balance → **Owes** |

---

## 🗂️ Project Structure

```
.
├── mess_utils.py   # custom module: meal_rate(), add_meal(), add_deposit(), add_bazar(), report()
├── main.py         # interactive while-loop menu, input validation, and member data
└── README.md
```

### `mess_utils.py`

| Function                                   | What it does                                                                                 |
| ------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `add_meal(members, name, meals)`           | Adds the given number of meals to a member                                                   |
| `add_deposit(members, name, amount)`       | Adds deposited money to a member's account                                                   |
| `add_bazar(bazar_list, date_str, name, amount)` | Appends a `(date, name, amount)` tuple to `bazar_list`                                   |
| `meal_rate(members, bazar_list)`           | Calculates and returns the meal rate (`0` if no meals exist yet) without printing            |
| `report(members, bazar_list, today)`       | Prints the full monthly settlement report, remaining fund, and highest bazar spender (bonus) |

### `main.py`

Imports `datetime` and `mess_utils`, initializes the `members` dictionary and `bazar_list`, and runs the interactive menu loop with input validation.

---

> Both files must be in the **same folder**, because `main.py` imports `mess_utils`.

---

## 🧠 How It Works

### Storing member data in a nested dictionary

```python
members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}
```

### Storing bazar expenses as a list of tuples

```python
bazar_list = [
    ("1 Dec", "Rafi", 2400),
    ("8 Dec", "Niloy", 2100),
]
```

### Calculating the meal rate cleanly

```python
def meal_rate(members, bazar_list):
    total_meals = sum(m["meals"] for m in members.values())
    if total_meals == 0:
        return 0
    total_bazar = sum(item[2] for item in bazar_list)
    return total_bazar / total_meals
```

### Finding the top bazar spender with `max()` (bonus)

```python
totals = {}
for _, person, amount in bazar_list:
    totals[person] = totals.get(person, 0) + amount
top_person = max(totals, key=totals.get)
```

`key=totals.get` compares the total bazar spending of each person and returns the name with the highest amount.

### Validating user input with `while` loops

```python
def ask_name(members, prompt="Member name: "):
    while True:
        name = input(prompt).strip()
        if name in members:
            return name
        print("No one with this name is in the mess.")
```

---

## 🧪 Expected Results

Using the test dataset (**Rafi:** 60 meals, ৳3,000 deposit | **Niloy:** 45 meals, ৳3,000 deposit | **Sakib:** 75 meals, ৳2,500 deposit | **Bazar:** ৳2,400 + ৳2,100 + ৳1,950 + ৳1,290):

| Check                         | Result                                |
| ----------------------------- | ------------------------------------- |
| Total meals                   | 180                                   |
| Total bazar                   | ৳7,740                                |
| Meal rate                     | ৳43.00                                |
| Rafi settlement               | Cost ৳2,580 → Gets back ৳420          |
| Niloy settlement              | Cost ৳1,935 → Gets back ৳1,065        |
| Sakib settlement              | Cost ৳3,225 → Owes ৳725               |
| Remaining in mess fund        | ৳760                                  |
| Bonus: highest bazar spender  | Rafi (৳3,690)                         |

---

## 🖥️ Sample Output

```
1. Add Meal
2. Add Deposit
3. Add Bazar
4. Monthly Report
5. Exit
Choose (1-5): 4

Date: 11 Dec 2026
Total Bazar: ৳7,740 | Meal Rate: ৳43.00
Rafi: Cost ৳2,580 -> Gets back ৳420
Niloy: Cost ৳1,935 -> Gets back ৳1,065
Sakib: Cost ৳3,225 -> Owes ৳725
Remaining in mess fund: ৳760
Highest bazar spender: Rafi (৳3,690)
```

---

## 📚 Concepts Practiced

- Nested dictionaries (`dict` inside `dict`)
- Lists of tuples and tuple unpacking
- Interactive CLI menus with `while True` loops
- Input validation and edge-case handling (zero-division protection)
- Writing and importing a custom Python module (`mess_utils.py`)
- Working with the built-in `datetime` module
- Generator expressions with `sum()` and dictionary aggregation with `.get()` and `max()`

---

## 🔮 Possible Improvements

- Save member records and bazar history to a JSON or CSV file so data persists between runs
- Allow adding or removing mess members dynamically from the menu
- Export the monthly settlement report to a text or PDF summary
- Add a detailed bazar history view showing all dates and entries

---

## 👤 Author

**Redwan Hasan**
Frontend developer based in Dhaka, Bangladesh
[GitHub](https://github.com/redwanhasan07208212)