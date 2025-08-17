#CONTROL FLOWS AND FUNCTIONS

price = float(input(" Enter the  original price: " ))  # Prompts user to enter a number

d_percentage = float(input("Enter the percentage:" ))/100     #20/100  # 20% as a decimal
#print(price)
#print(d_percentage)
discount = price * d_percentage
#print(discount)
discounted_price = price - discount
#print(discounted_price)

if d_percentage >= 20/100:
  print("Price after discount:", discounted_price)

else:
  print("Price if discount is below 20% :",price)