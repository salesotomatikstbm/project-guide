# Currency Converter
def currency_converter():
    # Exchange rates (fixed)
    exchange_rates = {
        'USD': 1.0,
        'EUR': 0.85,
        'GBP': 0.75,
        'INR': 74.5,
        'JPY': 110.0
    }
    
    print("=== CURRENCY CONVERTER ===")
    
    while True:
        print("\nAvailable currencies: USD, EUR, GBP, INR, JPY")
        
        # Get amount input
        amount_input = input("Enter amount: ")
        if amount_input.replace('.', '').isdigit():
            amount = float(amount_input)
        else:
            print("Error: Please enter a valid number!")
            continue
        
        # Get currencies
        from_curr = input("From currency: ").upper()
        to_curr = input("To currency: ").upper()
        
        # Check if currencies are valid
        if from_curr not in exchange_rates:
            print(f"Error: Currency '{from_curr}' not supported!")
            continue
            
        if to_curr not in exchange_rates:
            print(f"Error: Currency '{to_curr}' not supported!")
            continue
        
        # Convert currency
        amount_in_usd = amount / exchange_rates[from_curr]
        converted_amount = amount_in_usd * exchange_rates[to_curr]
        
        # Display result
        print(f"\n{amount} {from_curr} = {converted_amount:.2f} {to_curr}")
        
        # Ask to continue
        again = input("\nConvert another? (y/n): ")
        if again.lower() != 'y':
            print("Thank you for using Currency Converter!")
            break

# Run the converter
currency_converter()