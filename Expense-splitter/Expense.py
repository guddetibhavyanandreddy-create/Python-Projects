"""
Expense Splitter - CLI (Week 1 mini-project)

Fill in every TODO yourself. Run with:  python expense_splitter.py
Topics practised: dicts, lists, functions, loops, f-strings, input/output.
"""

# Each expense: {"payer": "Ravi", "amount": 900.0, "participants": ["Ravi", "Anu", "Sam"], "note": "Dinner"}
expenses = []
people = set()


def add_person(name):
    name=name.strip().title()
    people.add(name)


def add_expense(payer, amount, participants, note=""):
    if amount <=0:
        print("Amount must be more than zero")
        return
    if payer not in people:
        print(f"{payer} is not in the given list")
        return
    for p in participants:
        if p not in people:
            print(f"{p} not added")
            return
    expense={"payer":payer,"amount":amount,"participants":participants,"note":note}
    expenses.append(expense)


def calculate_balances():
    """Return {name: balance}. Positive = should receive money, negative = owes money."""
    balances = {name: 0.0 for name in people}
    for e in expenses:
        balances[e["payer"]] += e["amount"]
        share=e["amount"]/len(e["participants"])
        for p in e["participants"]:
            balances[p] -=share

    return balances


def settle_up(balances):
    """Return a list of (debtor, creditor, amount) that clears every balance."""
    settlements = []
    creditors=[]
    debtors=[]
    for name in balances:
        if balances[name]>0:
            creditors.append([name,balances[name]])
        elif balances[name]<0:
            debtors.append([name,-balances[name]])
    for debtor in debtors:
        for creditor in creditors:
            if debtor[1]<0.01:
                break
            if creditor[1]<0.01:
                continue
            pay=min(debtor[1],creditor[1])
            settlements.append((debtor[0],creditor[0],round(pay,2)))
            debtor[1]-=pay
            creditor[1]-=pay

    return settlements


def show_summary():
    if not expenses:
        print("No expenses added yet.")
        return
    print("\n--- Expense Summary ---")
    for e in expenses:
        print(f"{e['note']}:{e['payer']} paid {e['amount']} for {', '.join(e['participants'])}")
    balances=calculate_balances()
    print("\n--- Balances ---")
    for name in balances:
        print(f"{name}: {balances[name]:.2f}")
    print("\n--- Settlements ---")
    for debtor,creditor,amount in settle_up(balances):
        print(f"{debtor} pays {creditor}: {amount:.2f}")


def menu():
       while True:
        print("1. Add person  2. Add expense  3. Show summary  4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            add_person(name)

        elif choice == "2":
            payer = input("Who paid? ").strip().title()
            amount = float(input("Amount: "))
            names = input("For whom? (e.g. Ravi, Anu, Sam): ")
            participants = []
            for n in names.split(","):
                participants.append(n.strip().title())
            note = input("Note: ")
            add_expense(payer, amount, participants, note)

        elif choice == "3":
            show_summary()

        elif choice == "4":
            print("Bye!")
            break


if __name__ == "__main__":
    menu()