expenses = []  # Create an empty list
while True:  # Repeat until the user enters done
    name = input("Expense name (or done): ")  # Read expense name
    if name.lower() == "done":  # Stop condition
        break  # Exit the loop
    amount = float(input("Amount: "))  # Convert amount to decimal
    expenses.append((name, amount))  # append() adds a tuple to the list
total = 0  # Start total at zero
for name, amount in expenses:  # Visit each recorded expense
    print(name, ":", amount)  # Display each expense
    total = total + amount  # Add amount to total
print("Total expenses:", round(total, 2))  # Display total
