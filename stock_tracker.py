from datetime import datetime

# ------------------------------
# CodeAlpha Stock Portfolio Tracker
# ------------------------------

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 170,
    "NFLX": 650,
    "META": 500,
    "NVDA": 135,
    "IBM": 190,
    "ORCL": 150
}

portfolio = {}
total_value = 0

print("=" * 55)
print("📈      CodeAlpha Stock Portfolio Tracker")
print("=" * 55)

print("\nAvailable Stocks\n")

for stock, price in stocks.items():
    print(f"{stock:<8} : ${price}")

print("\nType 'done' to finish.\n")

while True:

    stock_name = input("Enter Stock Name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("❌ Stock not available.\n")
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        portfolio[stock_name] = quantity

    except ValueError:
        print("Please enter a valid number.\n")


print("\n" + "=" * 55)
print("              PORTFOLIO SUMMARY")
print("=" * 55)

for stock, quantity in portfolio.items():

    value = stocks[stock] * quantity
    total_value += value

    print(f"{stock:<8} x {quantity:<4} = ${value}")

print("-" * 55)
print(f"Total Investment Value : ${total_value}")

current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

with open("portfolio.txt", "w") as file:

    file.write("CodeAlpha Stock Portfolio Tracker\n")
    file.write("=" * 40 + "\n\n")

    for stock, quantity in portfolio.items():

        value = stocks[stock] * quantity

        file.write(f"{stock} x {quantity} = ${value}\n")

    file.write("\n")
    file.write(f"Total Investment : ${total_value}\n")
    file.write(f"Generated On : {current_time}")

print("\n✅ Portfolio saved successfully as 'portfolio.txt'")