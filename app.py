import numpy as np
from prettytable import PrettyTable

# List of friends
friends = ["Alice", "Bob", "Carol", "David"]

# Create an expense matrix with zeros
n = len(friends)
expenses = np.zeros((n, n))

# Store expense history
expense_history = []


# Function 1: Add expense
def add_expense(payer, beneficiaries, amount):
    payer_id = friends.index(payer)

    share_per_person = amount / len(beneficiaries)

    for beneficiary in beneficiaries:
        beneficiary_id = friends.index(beneficiary)
        expenses[payer_id][beneficiary_id] += share_per_person


# Function 2: Calculate settlement
def calculate_settlement():
    total_paid = np.sum(expenses, axis=1)
    total_owed = np.sum(expenses, axis=0)

    settlement = total_paid - total_owed

    return settlement


# Function 3: Display settlement
def display_settlement():
    settlement = calculate_settlement()

    table = PrettyTable()
    table.field_names = ["Friend", "Settlement"]

    for friend, amount in zip(friends, settlement):
        if amount > 0:
            status = f"Should receive ₹{amount:.2f}"
        elif amount < 0:
            status = f"Owes ₹{abs(amount):.2f}"
        else:
            status = "Already settled"

        table.add_row([friend, status])

    print("\nSettlement Details:")
    print(table)


# Function 4: Suggest payments
def suggest_payment():
    settlement = calculate_settlement()

    creditors = []
    debtors = []

    for friend, amount in zip(friends, settlement):
        if amount > 0:
            creditors.append([friend, amount])
        elif amount < 0:
            debtors.append([friend, -amount])

    transactions = []

    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):
        debtor_name, debtor_amount = debtors[i]
        creditor_name, creditor_amount = creditors[j]

        payment = min(debtor_amount, creditor_amount)

        transactions.append(
            (debtor_name, creditor_name, payment)
        )

        debtor_amount -= payment
        creditor_amount -= payment

        debtors[i][1] = debtor_amount
        creditors[j][1] = creditor_amount

        if debtor_amount == 0:
            i += 1

        if creditor_amount == 0:
            j += 1

    return transactions


# Display expense history
def display_expense_history():
    table = PrettyTable()
    table.field_names = [
        "Description",
        "Category",
        "Paid By",
        "Beneficiaries",
        "Amount"
    ]

    for expense in expense_history:
        table.add_row([
            expense["Description"],
            expense["Category"],
            expense["Payer"],
            ", ".join(expense["Beneficiaries"]),
            f"₹{expense['Amount']:.2f}"
        ])

    print("\nExpense History:")
    print(table)


# Get expense details from the user
while True:
    print("\nEnter expense details")

    description = input("Enter expense description: ")

    category = input(
        "Enter expense category (Accommodation/Food/Travel): "
    )

    payer = input("Who paid? ")

    if payer not in friends:
        print("Invalid payer name. Please enter a valid friend name.")
        continue

    beneficiaries_input = input(
        "Enter beneficiaries separated by commas: "
    )

    beneficiaries = [
        name.strip()
        for name in beneficiaries_input.split(",")
    ]

    invalid_beneficiaries = [
        name for name in beneficiaries
        if name not in friends
    ]

    if invalid_beneficiaries:
        print("Invalid beneficiary name.")
        continue

    try:
        amount = float(input("Enter total amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            continue

    except ValueError:
        print("Invalid amount. Please enter a number.")
        continue

    # Add expense
    add_expense(payer, beneficiaries, amount)

    # Save expense history
    expense_history.append({
        "Description": description,
        "Category": category,
        "Payer": payer,
        "Beneficiaries": beneficiaries,
        "Amount": amount
    })

    choice = input(
        "\nDo you want to add another expense? (yes/no): "
    ).lower()

    if choice != "yes":
        break


# Calculate final settlement
settlement = calculate_settlement()

print("\nTotal Paid:")
print(np.sum(expenses, axis=1))

print("\nTotal Owed:")
print(np.sum(expenses, axis=0))

print("\nNet Settlement:")
print(settlement)

print("\nFriends:")
print(friends)

print("\nExpense Matrix After Adding Expenses:")
print(expenses)

# Display results
display_settlement()


# Display suggested payments
transactions = suggest_payment()

print("\nSuggested Payments:")

for debtor, creditor, amount in transactions:
    print(f"{debtor} should pay {creditor} ₹{amount:.2f}")


# Display expense history
display_expense_history()