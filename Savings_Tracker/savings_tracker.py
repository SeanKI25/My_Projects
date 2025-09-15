from saves import Savings
from typing import List
import calendar
import datetime
import os
import csv


def main():
    print("Savings Tracker!")
    saves_file_path = "savings.csv"

    
    # Get user to put in their expense
    saves = get_user_saves()
    
    
    # Write their expense to a file
    save_savings_to_file(saves, saves_file_path)
    
    # Read file and summarise
    summarise_savings(saves_file_path)
    

def get_user_saves():
    print(f" Getting User Savings")
    savings_name = input("Enter savings description (e.g., Emergency Fund): ")
    
    while True:
        try:
            savings_amount = float(input ("Enter expense amount: "))
            break
        except ValueError:
            print("Please enter a valid number for savings amount.")
            
    savings_categories = ["Car", "Home", "Savings"]
    
    while True:
        
        value_range = f"[1 -{len(savings_categories)}]"
        try:
            selected_index = int(input(f"Enter a category number {value_range}: ")) -1
            
            if selected_index in range(len(savings_categories)):
                selected_category = savings_categories[selected_index]
                new_savings = Savings(name=savings_name, category=selected_category, amount=savings_amount)
                return new_savings
            else:
                print("Invalid category. Please try again!")
        except ValueError:
            print("Please enter a valid number.")
            
    
    
def save_savings_to_file(saves: Savings, saves_file_path: str):
    print(f" Saving User Savings Amount: {saves} to {saves_file_path}")
    
    file_exists = os.path.exists(saves_file_path) and os.path.getsize(saves_file_path) > 0
    with open(saves_file_path, "a") as f:
        if not file_exists:
            f.write("Name, Category, Amount\n")  # Header for CSV
        f.write(f"{saves.name}, {saves.category}, {saves.amount}\n")
      
    
def summarise_savings(saves_file_path: str):
    print(f" Summarising User Expense")
    savings : List[Savings] = []
    try:
        with open(saves_file_path, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if row:
                    savings_name, savings_category, savings_amount = row
                    line_saves = Savings(name=savings_name, amount=float(savings_amount), category=savings_category)
                    savings.append(line_saves)
    except FileNotFoundError:
        print(f"No savings file found at {saves_file_path}.")
        return
        
    amount_by_category ={}
    for saves in savings:
        key = saves.category
        if key in amount_by_category:
            amount_by_category[key] += saves.amount
        else:
            amount_by_category[key] = saves.amount
     
    print("Savings By Category: ")       
    for key, amount in amount_by_category.items():
        print(f" {key}: ${amount:.2f}")
        
    total_saved = sum([x.amount for x in savings])
    print(f"You've saved ${total_saved:.2f} this month!")
    
    
    #Get the current date
    now = datetime.datetime.now()
    
    #Get the number of days in the current month
    days_in_month = calendar.monthrange(now.year, now.month)[1]

    remaining_days = days_in_month - now.day
    
    print("Remaining days in the current month:", remaining_days)



# This allows the app to run directly from here
if __name__=="__main__":
    main()