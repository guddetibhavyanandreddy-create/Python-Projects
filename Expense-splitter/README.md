Expense Splitter

A small command-line tool to split shared expenses between friends and figure out who owes whom.

Add people, add expenses (who paid, how much, who it was split between), and it works out each person's balance and the payments needed to settle up. Data is saved to a JSON file so it's still there next time.

Run
python Expense.py
Example
Dinner - Ravi paid 900.00 for Ravi, Anu, Sam
Cab - Anu paid 300.00 for Anu, Sam

Balances:
  Ravi: +600.00
  Anu: -150.00
  Sam: -450.00

Who pays whom:
  Anu pays Ravi Rs 150.00
  Sam pays Ravi Rs 450.00
How it works

Balances are calculated in one pass over the expenses using a dictionary. To settle up, people are split into those who owe money and those who are owed, and debts are matched greedily, paying the smaller of the two amounts each time.