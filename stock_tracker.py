
# CodeAlpha Task 2: Stock Portfolio Tracker

# Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

number = int(input("\nHow many different stocks do you own? "))

for i in range(number):
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            price = stock_prices[stock_name]
            investment = price * quantity

            total_investment += investment

            portfolio.append(
                f"{stock_name} - Quantity: {quantity}, "
                f"Price: ${price}, Value: ${investment}"
            )

            print("Stock added successfully!")
        else:
            print("Quantity must be greater than zero.")
    else:
        print("Stock not available!")

print("\n===== PORTFOLIO SUMMARY =====")

for item in portfolio:
    print(item)

print(f"\nTotal Investment: ${total_investment}")

# Save results in a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n\n")

    for item in portfolio:
        file.write(item + "\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")
