# ==============================
# 🌸 DAILY EXPENSE TRACKER 🌸
# Developed by Hephzibah K
# ==============================

import datetime

expenses = []

def add_expense():
    print("\n💰 Add a New Expense 💰")
    item = input("Enter item name: ").title()
    cost = float(input("Enter cost (₹): "))
    date = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
    expenses.append({"item": item, "cost": cost, "date": date})
    print(f"✅ Added: {item} - ₹{cost}\n")

def view_expenses():
    print("\n📜 Expense Summary 📜")
    if not expenses:
        print("No expenses recorded yet.")
        return
    total = 0
    print(f"{'Item':<20}{'Cost (₹)':<10}{'Date & Time'}")
    print("-" * 45)
    for exp in expenses:
        print(f"{exp['item']:<20}{exp['cost']:<10}{exp['date']}")
        total += exp['cost']
    print("-" * 45)
    print(f"Total Spent: ₹{total}\n")

def save_to_file():
    with open("expenses.txt", "w", encoding="utf-8") as f:
        f.write("🌸 Daily Expense Tracker 🌸\n")
        f.write(f"{'Item':<20}{'Cost (₹)':<10}{'Date & Time'}\n")
        f.write("-" * 45 + "\n")
        total = 0
        for exp in expenses:
            f.write(f"{exp['item']:<20}{exp['cost']:<10}{exp['date']}\n")
            total += exp['cost']
        f.write("-" * 45 + "\n")
        f.write(f"Total Spent: ₹{total}\n")
    print("💾 Expenses saved to 'expenses.txt' successfully!\n")

def main():
    print("🌸 Welcome to Daily Expense Tracker 🌸")
    while True:
        print("1️⃣ Add Expense")
        print("2️⃣ View Expenses")
        print("3️⃣ Save to File")
        print("4️⃣ Exit")
        choice = input("Choose an option (1-4): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            save_to_file()
        elif choice == '4':
            print("👋 Thank you for using Daily Expense Tracker!")
            break
        else:
            print("⚠️ Invalid choice, please try again!\n")

if __name__ == "__main__":
    main()
# ---THE END---