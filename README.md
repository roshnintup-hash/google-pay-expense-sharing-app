# AI Google Pay Expense Sharing

## Project Description

AI Google Pay Expense Sharing is a Python-based application that helps friends manage and share their expenses. The program calculates how much each person paid, how much each person owes, and suggests who should pay whom to settle the expenses.

The application supports different expense categories such as Accommodation, Food, and Travel.

## Features

* Add multiple shared expenses
* Enter expense description and category
* Select the person who paid the expense
* Add beneficiaries for each expense
* Calculate equal expense sharing
* Calculate total paid and total owed
* Calculate net settlement
* Identify who should receive money
* Identify who owes money
* Suggest payments to settle expenses
* Display expense history in table format
* Input validation for payer, beneficiaries, and amount

## Technologies Used

* Python
* NumPy
* PrettyTable

## Project Workflow

1. The user enters expense details.
2. The user enters the expense description and category.
3. The user selects who paid the expense.
4. The user enters the beneficiaries.
5. The program divides the expense equally among the beneficiaries.
6. The expense is stored in a NumPy expense matrix.
7. The program calculates total paid and total owed.
8. Net settlement is calculated.
9. The program displays who should receive and who owes money.
10. The program suggests payments to settle the expenses.
11. The complete expense history is displayed using PrettyTable.

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the application using:

```bash
python app.py
```

## Example Expense Categories

* Accommodation
* Food
* Travel

## Output

The application displays:

* Total Paid
* Total Owed
* Net Settlement
* Expense Matrix
* Settlement Details
* Suggested Payments
* Expense History

## Project Files

```text
google_pay_expense_sharing/
│
├── app.py
├── requirements.txt
└── README.md
```
