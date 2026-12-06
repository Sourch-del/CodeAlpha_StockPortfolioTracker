import csv

def stock_portfolio_tracker():
    # Hardcoded dictionary of predefined stock prices (in USD)
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOGL": 140.0,
        "MSFT": 420.0,
        "AMZN": 185.0
    }

    portfolio = []
    total_investment = 0.0

    print("=== Welcome to the Stock Portfolio Tracker ===")
    print("Available Stocks & Current Prices:")
    for symbol, price in stock_prices.items():
        print(f" - {symbol}: ${price:.2f}")
    print("\nEnter stock symbols and quantities (type 'done' when finished).\n")

    # Loop to take user inputs
    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL) or 'done' to finish: ").upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print(f"Error: '{stock_name}' is not in the available stock list. Please try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.\n")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number for quantity.\n")
            continue

        price = stock_prices[stock_name]
        investment_value = price * quantity
        total_investment += investment_value

        portfolio.append({
            "symbol": stock_name,
            "quantity": quantity,
            "price": price,
            "value": investment_value
        })

        print(f"Added {quantity} shares of {stock_name} (${investment_value:.2f}).\n")

    # Display summary if portfolio is not empty
    if not portfolio:
        print("\nNo stocks were added to your portfolio. Exiting.")
        return

    print("\n=== Portfolio Summary ===")
    print(f"{'Stock':<10} {'Quantity':<10} {'Price ($)':<12} {'Total Value ($)':<15}")
    print("-" * 50)
    for item in portfolio:
        print(f"{item['symbol']:<10} {item['quantity']:<10} {item['price']:<12.2f} {item['value']:<15.2f}")
    print("-" * 50)
    print(f"Total Investment Value: ${total_investment:.2f}\n")

    # Optional: Save the result to a .txt or .csv file
    save_choice = input("Do you want to save this summary to a file? (yes/no): ").lower().strip()
    if save_choice in ["yes", "y"]:
        file_format = input("Choose file format ('txt' or 'csv'): ").lower().strip()

        if file_format == "txt":
            with open("portfolio_summary.txt", "w") as file:
                file.write("=== Stock Portfolio Summary ===\n")
                for item in portfolio:
                    file.write(f"{item['symbol']} - Qty: {item['quantity']}, Price: ${item['price']:.2f}, Total: ${item['value']:.2f}\n")
                file.write(f"\nTotal Investment Value: ${total_investment:.2f}\n")
            print("Saved successfully to 'portfolio_summary.txt'!")

        elif file_format == "csv":
            with open("portfolio_summary.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Stock Symbol", "Quantity", "Price ($)", "Total Value ($)"])
                for item in portfolio:
                    writer.writerow([item["symbol"], item["quantity"], item["price"], item["value"]])
                writer.writerow(["", "", "Total Investment", total_investment])
            print("Saved successfully to 'portfolio_summary.csv'!")

        else:
            print("Invalid format selected. Results were not saved to a file.")

if __name__ == "__main__":
    stock_portfolio_tracker()