#!/usr/bin/env python3
"""
Simple currency converter - Python version (fallback when Java is broken)
Provides the same functionality as the Java GUI version, but in command-line
"""

import sys

class Currency:
    def __init__(self, name, short_name):
        self.name = name
        self.short_name = short_name
        self.exchange_values = {}
    
    def set_default_values(self):
        currency = self.name
        
        if currency == "US Dollar":
            self.exchange_values = {"USD": 1.00, "EUR": 0.93, "GBP": 0.66, "CHF": 1.01, "CNY": 6.36, "JPY": 123.54}
        elif currency == "Euro":
            self.exchange_values = {"USD": 1.073, "EUR": 1.00, "GBP": 0.71, "CHF": 1.08, "CNY": 6.83, "JPY": 132.57}
        elif currency == "British Pound":
            self.exchange_values = {"USD": 1.51, "EUR": 1.41, "GBP": 1.00, "CHF": 1.52, "CNY": 9.60, "JPY": 186.41}
        elif currency == "Swiss Franc":
            self.exchange_values = {"USD": 0.99, "EUR": 0.93, "GBP": 0.66, "CHF": 1.00, "CNY": 6.33, "JPY": 122.84}
        elif currency == "Chinese Yuan Renminbi":
            self.exchange_values = {"USD": 0.16, "EUR": 0.15, "GBP": 0.11, "CHF": 0.16, "CNY": 1.00, "JPY": 19.41}
        elif currency == "Japanese Yen":
            self.exchange_values = {"USD": 0.008, "EUR": 0.007, "GBP": 0.005, "CHF": 0.008, "CNY": 0.051, "JPY": 1.000}

def init_currencies():
    currencies = [
        Currency("US Dollar", "USD"),
        Currency("Euro", "EUR"),
        Currency("British Pound", "GBP"),
        Currency("Swiss Franc", "CHF"),
        Currency("Chinese Yuan Renminbi", "CNY"),
        Currency("Japanese Yen", "JPY"),
    ]
    
    for c in currencies:
        c.set_default_values()
    
    return currencies

def convert_currency(amount, exchange_rate):
    result = amount * exchange_rate
    return round(result, 2)

def main():
    print("\n" + "="*50)
    print("CURRENCY CONVERTER (Python Version)")
    print("="*50 + "\n")
    
    currencies = init_currencies()
    currency_names = [c.name for c in currencies]
    
    while True:
        print("\nAvailable currencies:")
        for i, name in enumerate(currency_names, 1):
            print(f"  {i}. {name}")
        print("  0. Exit")
        
        try:
            choice1 = int(input("\nSelect currency to convert FROM (number): "))
            if choice1 == 0:
                print("Goodbye!")
                break
            if choice1 < 1 or choice1 > len(currency_names):
                print("Invalid choice!")
                continue
            
            choice2 = int(input("Select currency to convert TO (number): "))
            if choice2 < 1 or choice2 > len(currency_names):
                print("Invalid choice!")
                continue
            
            amount = float(input("Enter amount: "))
            
            from_currency = currencies[choice1 - 1]
            to_currency = currencies[choice2 - 1]
            exchange_rate = from_currency.exchange_values.get(to_currency.short_name)
            
            if exchange_rate is None:
                print(f"Error: Cannot convert {from_currency.name} to {to_currency.name}")
                continue
            
            result = convert_currency(amount, exchange_rate)
            
            print(f"\nResult: {amount:.2f} {from_currency.name} = {result:.2f} {to_currency.name}\n")
            print("-" * 50)
            
        except ValueError:
            print("Invalid input! Please enter numbers.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
