import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
HEADERS = ["id", "date", "description", "amount", "category"]

# Create CSV file if it doesn't exist
def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

# Generate Expense ID
def generate_id():
    return str(int(datetime.now().timestamp()))

# Add Expense
def add_expense():
    desc = input("Enter Description: ")
    amount = input("Enter Amount: ")
    category = input("Enter Category: ")

    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount!")
        return

    if category.strip() == "":
        print("Category cannot be empty!")
        return

    expense_id = generate_id()
    date = datetime.now().strftime("%Y-%m-%d")

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([expense_id, date, desc, amount, category])

    print("Expense Added Successfully!")

# View All Expenses
def view_all():
    total = 0
    count = 0

    with open(CSV_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        print("\nID\tDate\t\tDescription\tAmount\tCategory")

        for row in reader:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t₹{row[3]}\t{row[4]}")
            total += float(row[3])
            count += 1

    print(f"\nTotal Records: {count}")
    print(f"Total Amount: ₹{total}")

# Search by Category
def search_category():
    category = input("Enter Category: ").lower()
    subtotal = 0
    found = False

    with open(CSV_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[4].lower() == category:
                print(row)
                subtotal += float(row[3])
                found = True

    if found:
        print("Category Total: ₹", subtotal)
    else:
        print("No matching records found.")

# Monthly Total
def monthly_total():
    month = input("Enter Month (YYYY-MM): ")
    total = 0

    with open(CSV_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[1].startswith(month):
                total += float(row[3])

    print("Monthly Total Spending: ₹", total)

# Delete by ID
def delete_expense():
    expense_id = input("Enter Expense ID to delete: ")
    rows = []

    with open(CSV_FILE, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    deleted = False

    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)

        for row in rows:
            if len(row) > 0 and row[0] == expense_id:
                deleted = True
                continue
            writer.writerow(row)

    if deleted:
        print("Expense Deleted Successfully!")
    else:
        print("Expense ID Not Found!")

# Main Menu
def run():
    ensure_csv()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All")
        print("3. Search by Category")
        print("4. Monthly Total")
        print("5. Delete by ID")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            search_category()
        elif choice == "4":
            monthly_total()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")

run()
