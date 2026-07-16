# Stock Portfolio Tracker
# CodeAlpha Python Internship - Task 2

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135
}

total_investment = 0
portfolio = []

print("========================================")
print("      STOCK PORTFOLIO TRACKER")
print("========================================")

while True:
    stock = input("\nEnter Stock Name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    portfolio.append((stock, quantity, investment))

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity, investment in portfolio:
    print(f"{stock} | Quantity: {quantity} | Value: ${investment}")

print("---------------------------------------")
print(f"Total Investment Value = ${total_investment}")

# Save to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=========================\n")

    for stock, quantity, investment in portfolio:
        file.write(f"{stock} | Quantity: {quantity} | Value: ${investment}\n")

    file.write("-------------------------\n")
    file.write(f"Total Investment Value = ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")