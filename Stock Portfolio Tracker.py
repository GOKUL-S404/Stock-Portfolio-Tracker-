
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

stock_name = input("Enter Stock Name (AAPL/TSLA/GOOGL/MSFT): ").upper()
quantity = int(input("Enter Quantity: "))

if stock_name in stock_prices:
    price = stock_prices[stock_name]
    total = price * quantity

    print("\n------ Portfolio Summary ------")
    print("Stock Name :", stock_name)
    print("Price per Share : $", price)
    print("Quantity :", quantity)
    print("Total Investment : $", total)

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Tracker\n")
        file.write(f"Stock Name: {stock_name}\n")
        file.write(f"Price per Share: ${price}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Investment: ${total}\n")

    print("\nPortfolio saved successfully in portfolio.txt")

else:
    print("Invalid stock name!")