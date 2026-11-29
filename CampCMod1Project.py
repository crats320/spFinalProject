'''

  * Class: 44-141 Computer Programming I

  * Author: Cami Camp

  * Description: Program asking a customer for billing information before outputting a receipt.

  * Due: 9-11-24

  * I pledge that I have completed the programming assignment independently.

  * I have not copied the code from a student or any source.

  * I have not given my code to any other student and will not share this code with anyone under any circumstances.

'''

# establish constant variables
TAX = 0.052
SUPER_SHOPPER = 300

# print receipt header
print("***********************************")
print("* Welcome to CampOnlineSuperStore.com *")
print("***********************************")
print("")

# ask user for input on billing information
item = input("Enter the name of the item that you would like to buy: ")
itemPrice = float(input("Enter the price of the item: "))
quantity = int(input("Enter the number of items: "))
contactName = input("Enter your name: ")
address = input("Enter shipping address: ")

# calculate the total that the customer is paying
totalPrice = round(float((itemPrice * quantity * TAX) + itemPrice * quantity), 2)

# billing information header
print("")
print("******Billing information******")
print("")

# print the billing information
print("Contact Name:", contactName)
print("Shipping Address:", address)
print("Item:", item)
print("Quantity:", quantity)

# print the total amount for the purchase
print(contactName, "the total bill for your purchase is $", totalPrice)
print("")

# check for super shopper and print the result
print("Were you a super shopper today?", totalPrice >= SUPER_SHOPPER)

# thank you for shopping receipt footer
print("")
print("*****Thank You For Shopping*****")