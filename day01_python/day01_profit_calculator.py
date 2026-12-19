cost_price = input("Cost of the product : ")
selling_price = input("Selling price of the product : ")

# converting the values into float

cost_price = float(cost_price)
selling_price = float(selling_price)

# calculating profit

profit = selling_price - cost_price

print(f"The profit on the product is : Rs. {profit:.2f}")