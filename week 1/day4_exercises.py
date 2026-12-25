# Day 4 - Conditional Statements and Loops

# Exercise 1: Check sufficient balance

print("Exercise 1: Balance Check")

balance = 5000
amount = float(input("Enter payment amount: "))

if amount <= 0:
    print("Invalid amount")
elif amount <= balance:
    print("Payment Successful")
    print("Remaining Balance:", balance - amount)
else:
    print("Insufficient Balance")


# Exercise 2: Check transaction amount

print("\nExercise 2: Transaction Limit")

amount = float(input("Enter transaction amount: "))

if amount > 10000:
    print("High Value Transaction")
else:
    print("Normal Transaction")


# Exercise 3: Calculate cashback

print("\nExercise 3: Cashback Calculation")

amount = float(input("Enter payment amount: "))

if amount >= 1000:
    cashback = amount * 0.05
else:
    cashback = amount * 0.02

print("Cashback:", cashback)


# Exercise 4: Print five transaction amounts

print("\nExercise 4: Transaction Amounts")

transactions = [100, 250, 500, 750, 1000]

for amount in transactions:
    print("Transaction Amount:", amount)


# Exercise 5: Calculate total transaction amount

print("\nExercise 5: Total Transactions")

total = 0

for amount in transactions:
    total = total + amount

print("Total Transaction Amount:", total)