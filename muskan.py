
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420
}

print("Available stocks: AAPL, TSLA, MSFT")


stock1 = input("Enter first stock name: ").upper()
qty1 = int(input(f"Enter quantity for {stock1}: "))

stock2 = input("Enter second stock name: ").upper()
qty2 = int(input(f"Enter quantity for {stock2}: "))

value1 = qty1 * prices[stock1]
value2 = qty2 * prices[stock2]
total_investment = value1 + value2

print("\n--- Summary ---")
print(f"{stock1}: {qty1} shares = ${value1}")
print(f"{stock2}: {qty2} shares = ${value2}")
print(f"Total Investment Value: ${total_investment}")

file = open("summary.txt", "w")
file.write(f"Total Investment: ${total_investment}")
file.close()

print("\nResult saved to summary.txt!")
