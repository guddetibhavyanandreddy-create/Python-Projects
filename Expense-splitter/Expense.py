import json

DATA_FILE = "expenses_data.json"

expenses = []
people = set()


def save_data():
    data = {"people": list(people), "expenses": expenses}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_data():
    try:
        with open(DATA_FILE) as f:
            data = json.load(f)
        people.update(data["people"])
        expenses.extend(data["expenses"])
    except FileNotFoundError:
        pass  # first run, nothing saved yet
    except (json.JSONDecodeError, KeyError):
        print("Couldn't read saved data, starting fresh")


def add_person(name):
    name = name.strip().title()
    if not name:
        print("Name can't be empty")
        return
    if name in people:
        print(name, "is already added")
        return
    people.add(name)
    save_data()


def add_expense(payer, amount, participants, note=""):
    if amount <= 0:
        print("Amount should be more than 0")
        return
    if payer not in people:
        print(payer, "is not added yet")
        return
    if not participants:
        print("Enter at least one person")
        return
    for p in participants:
        if p not in people:
            print(p, "is not added yet")
            return

    expenses.append({
        "payer": payer,
        "amount": amount,
        "participants": participants,
        "note": note,
    })
    save_data()


def calculate_balances():
    balances = {name: 0.0 for name in people}
    for e in expenses:
        balances[e["payer"]] += e["amount"]
        share = e["amount"] / len(e["participants"])
        for p in e["participants"]:
            balances[p] -= share
    return balances


def settle_up(balances):
    creditors = []  # people who should get money
    debtors = []    # people who owe money
    for name, bal in balances.items():
        if bal > 0.01:
            creditors.append([name, bal])
        elif bal < -0.01:
            debtors.append([name, -bal])

    settlements = []
    for debtor in debtors:
        for creditor in creditors:
            if debtor[1] < 0.01:
                break
            if creditor[1] < 0.01:
                continue
            pay = min(debtor[1], creditor[1])
            settlements.append((debtor[0], creditor[0], round(pay, 2)))
            debtor[1] -= pay
            creditor[1] -= pay
    return settlements


def show_summary():
    if not expenses:
        print("No expenses yet")
        return

    print("\nExpenses:")
    for e in expenses:
        print(f"  {e['note'] or 'Expense'} - {e['payer']} paid {e['amount']:.2f} for {', '.join(e['participants'])}")

    balances = calculate_balances()
    print("\nBalances:")
    for name, bal in balances.items():
        print(f"  {name}: {bal:+.2f}")

    print("\nWho pays whom:")
    settlements = settle_up(balances)
    if not settlements:
        print("  All settled")
    for debtor, creditor, amount in settlements:
        print(f"  {debtor} pays {creditor} Rs {amount:.2f}")


def reset_data():
    if input("Clear everything? (y/n): ").strip().lower() == "y":
        people.clear()
        expenses.clear()
        save_data()
        print("Cleared")


def menu():
    load_data()
    while True:
        print("\n1. Add person\n2. Add expense\n3. Show summary\n4. Reset\n5. Exit")
        choice = input("> ").strip()

        if choice == "1":
            add_person(input("Name: "))

        elif choice == "2":
            payer = input("Paid by: ").strip().title()
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Enter a valid number")
                continue
            names = input("Split between (comma separated): ")
            participants = [n.strip().title() for n in names.split(",") if n.strip()]
            note = input("Note: ").strip()
            add_expense(payer, amount, participants, note)

        elif choice == "3":
            show_summary()

        elif choice == "4":
            reset_data()

        elif choice == "5":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()
