# Day 3 - Python Basics
# FinTech Transaction Example

# Variables and data types
customer = "Customer1"
balance = 5000.0
transaction_id = 101
payment_success = True

print("Customer Name:", customer)
print("Transaction ID:", transaction_id)
print("Available Balance:", balance)

# Input and type conversion
amount = float(input("Enter payment amount: "))

# Arithmetic operations
remaining_balance = balance - amount
cashback = amount * 0.05

# Output
print("\n--- Transaction Details ---")
print("Payment Amount:", amount)
print("Remaining Balance:", remaining_balance)
print("Cashback (5%):", cashback)

# Display data types
print("\n--- Data Types ---")
print("Customer:", type(customer))
print("Balance:", type(balance))
print("Transaction ID:", type(transaction_id))
print("Payment Status:", type(payment_success))