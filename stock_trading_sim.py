amount = 1000
portfolio_var = 0
money_end = amount
investment_var = []
transac_price = 0.0090

def buy_share(price, quantity):
    global portfolio_var, money_end
    allocated_money = quantity * price
    money_end = money_end - allocated_money - transac_price * allocated_money
    portfolio_var += quantity
    if investment_var == []:
        investment_var.append(allocated_money)
    else:
        investment_var.append(allocated_money)
        investment_var[-1] += investment_var[-2]
        
def sell_share(price, quantity):
    global portfolio_var, money_end
    allocated_money = quantity * price
    money_end = money_end + allocated_money - transac_price * allocated_money
    portfolio_var -= quantity
    investment_var.append(-allocated_money)
    investment_var[-1] += investment_var[-2]
    
price = 100

print("Money Left: ", money_end)
print("Portfolio Value: ", portfolio_var)
print("Investment record: ", investment_var)

buy_share(4, price)

print("Money Left: ", money_end)
print("Portfolio Value: ", portfolio_var)
print("Investment record: ", investment_var)

sell_share(2, price)

print("Money Left: ", money_end)
print("Portfolio Value: ", portfolio_var)
print("Investment record: ", investment_var)




