"""Task 2: Stock Portfolio Tracker - track shares and total investment value."""

# Hardcoded prices (USD per share). You can edit or add stocks here.
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 370,
    "AMZN": 150,
}


def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")
    print("\nType 'done' when you finish adding stocks.\n")

    portfolio = {}

    while True:
        symbol = input("Stock symbol: ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Stock not found. Choose from the list above.\n")
            continue
        try:
            quantity = int(input(f"Quantity of {symbol}: "))
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a positive whole number.\n")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.\n")

    if not portfolio:
        print("No stocks entered.")
        return

    total = 0
    lines = ["Stock | Shares | Price | Value"]
    print("\n--- Your Portfolio ---")
    for symbol, qty in portfolio.items():
        value = qty * STOCK_PRICES[symbol]
        total += value
        line = f"{symbol} | {qty} | ${STOCK_PRICES[symbol]} | ${value}"
        lines.append(line)
        print(line)
    lines.append(f"Total investment: ${total}")
    print(f"\nTotal investment: ${total}")

    save = input("\nSave results to a file? (y/n): ").strip().lower()
    if save == "y":
        filename = input("File name (e.g. portfolio.txt): ").strip()
        if not filename:
            filename = "portfolio.txt"
        with open(filename, "w") as f:
            f.write("\n".join(lines))
        print(f"Saved to {filename}")


if __name__ == "__main__":
    main()
