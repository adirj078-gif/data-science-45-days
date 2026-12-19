spending_a = input("Enter the spending of customer A: ")
spending_b = input("Enter the spending of customer B: ")
spending_c = input("Enter the spending of customer C: ")

# converting them in float after taking the input

spending_a = float(spending_a)
spending_b = float(spending_b)
spending_c = float(spending_c)

# calculating the total spending of the combined three customers

total_spending = spending_a + spending_b + spending_c 

average_spending = total_spending / 3

print(f"The total spending of three customer is : {total_spending:.2f}")
print(f"The average spending of the three customers is : {average_spending:.2f}")