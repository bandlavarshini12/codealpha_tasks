stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker")

while True:

    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Added:", stock_name)
        print("Investment Value:", investment)

    else:
        print("❌ Stock not found!")


print("\n✅ Total Investment Value:", total_investment)

file = open("portfolio.txt", "w")
file.write("Total Investment Value: " + str(total_investment))
file.close()

print("📁 Result saved in portfolio.txt")