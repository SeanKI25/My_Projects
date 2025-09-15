import requests

def convert_currency():
    try:
        from_currency = input("Enter in the currency you would like to convert from: ").upper()
        to_currency = input("Enter in the currency you would like to convert to: ").upper()

        amount = float(input("Enter the amount of money: "))

        response = requests.get(f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}")

        if response.status_code == 200:
            data = response.json()
            if to_currency in data['rates']:
                converted_amount = data['rates'][to_currency]
                print(f"{amount} {from_currency} is {converted_amount:.2f} {to_currency}")
            else:
                print(f"Error: The currency '{to_currency}' is not available.")
        else:
            print(f"Error: Unable to fetch data from the API. Status code: {response.status_code}")
    
    except ValueError:
        print("Please enter a valid number for the amount.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        
if __name__ == "__main__":
    convert_currency()