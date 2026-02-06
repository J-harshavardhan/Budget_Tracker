"""
💰 WEEKLY BUDGET MANAGEMENT TRACKER FOR STUDENT 💰
=================================================
Pure Python version (NO external libraries)

Features:
✓ Beginner friendly
✓ Progress bar visualization
✓ Input validation
✓ Smart spending advice
✓ Modular & clean code
=================================================
"""

# ========== UTILITY FUNCTIONS ==========

def get_float(prompt):
    """Safely get a positive float from user"""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("❌ Enter a valid positive number.")


# ========== DISPLAY FUNCTIONS ==========

def show_welcome():
    print("\n💰 WELCOME TO BUDGET TRACKER 💰")
    print("-" * 40)


def show_progress(spent, budget):
    if budget == 0:
        percent = 0
    else:
        percent = spent / budget

    bar_length = 20
    filled = int(bar_length * percent)
    bar = "█" * filled + "-" * (bar_length - filled)

    print(f"📊 Budget Usage: |{bar}| {percent * 100:.1f}%")


def smart_advice(spent, budget):
    if budget == 0:
        return "⚠ No budget set."

    ratio = spent / budget

    if ratio < 0.4:
        return "💎 You're doing great! Keep saving."
    elif ratio < 0.7:
        return "👍 Balanced spending. Good job."
    elif ratio < 1:
        return "⚠ Careful! Budget is getting tight."
    else:
        return "🚨 Over budget! Time to stop spending."


# ========== CORE LOGIC FUNCTIONS ==========

def get_budget_status(budget, spent):
    remaining = budget - spent
    percent_spent = (spent / budget) * 100 if budget > 0 else 0

    print(f"\nBudget    : ${budget:.2f}")
    print(f"Spent     : ${spent:.2f}")
    print(f"Remaining : ${remaining:.2f} ({100 - percent_spent:.1f}% left)")

    if remaining > budget * 0.5:
        print("✓ Status: Good!")
    elif remaining > 0:
        print("⚠ Status: Be careful!")
    else:
        print("❌ Status: Over budget!")

    show_progress(spent, budget)
    print(smart_advice(spent, budget))

    return remaining


def can_buy(price, remaining):
    return price > 0 and price <= remaining


def calculate_discount(price, discount_percent):
    discount = price * (discount_percent / 100)
    final_price = price - discount

    print(f"Original Price : ${price:.2f}")
    print(f"Discount       : {discount_percent}% (-${discount:.2f})")
    print(f"Final Price    : ${final_price:.2f}")

    return final_price


# ========== MAIN PROGRAM ==========

def main():
    show_welcome()

    budget = get_float("Enter your weekly budget: $")
    total_spent = 0.0
    purchase_count = 0
    keep_going = True

    while keep_going:
        remaining = get_budget_status(budget, total_spent)

        print("\n" + "=" * 40)
        print("MENU")
        print("1. Add a purchase")
        print("2. Buy multiple items")
        print("3. Calculate discount")
        print("4. Exit")
        print("=" * 40)

        choice = input("Choose (1-4): ")

        # OPTION 1: SINGLE PURCHASE
        if choice == '1':
            item = input("Item name: ")
            price = get_float("Item price: $")

            if can_buy(price, remaining):
                confirm = input("Confirm purchase? (yes/no): ").lower()
                if confirm == "yes":
                    total_spent += price
                    purchase_count += 1
                    print("✓ Purchase successful!")
            else:
                print("❌ Not enough budget.")

        # OPTION 2: MULTIPLE ITEMS
        elif choice == '2':
            print("\nEnter items (type 'done' to finish)")
            cart_total = 0.0
            items = 0

            while True:
                name = input("Item name: ")
                if name.lower() == "done":
                    break
                if name.strip() == "":
                    print("❌ Empty name! Try again.")
                    continue

                price = get_float("Price: $")
                cart_total += price
                items += 1
                print("✓ Item added")

            if items == 0:
                print("No items added.")
            elif cart_total <= remaining:
                confirm = input("Buy all items? (yes/no): ").lower()
                if confirm == "yes":
                    total_spent += cart_total
                    purchase_count += items
                    print("✓ Cart purchased!")
            else:
                print("❌ Cart exceeds budget.")

        # OPTION 3: DISCOUNT
        elif choice == '3':
            price = get_float("Original price: $")
            discount = int(get_float("Discount %: "))

            if 0 <= discount <= 100:
                final_price = calculate_discount(price, discount)
                if can_buy(final_price, remaining):
                    print("✓ You can afford this!")
                else:
                    print("❌ Still too expensive.")
            else:
                print("❌ Invalid discount.")

        # OPTION 4: EXIT
        elif choice == '4':
            keep_going = False
            print("Exiting program...")

        else:
            print("❌ Invalid choice.")

    # FINAL SUMMARY
    print("\n" + "=" * 40)
    print("FINAL SUMMARY")
    print("=" * 40)
    print(f"Budget          : ${budget:.2f}")
    print(f"Total Spent     : ${total_spent:.2f}")
    print(f"Remaining       : ${budget - total_spent:.2f}")
    print(f"Total Purchases : {purchase_count}")
    print(smart_advice(total_spent, budget))
    print("\nThanks for using Budget Tracker! 👋")


# ========== RUN ==========
if __name__ == "__main__":
    main()
