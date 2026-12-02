'''

This code is a rewritten version of the Module 1 Project for Programming I.
This code is intended to act as an online receipt generator.

'''

# ESTABLISHING CONSTANT VARIABLES
tax = 0.052
superShopper = 300.00
maxPrice = 10000.00
maxQuantity = 10000
maxItemLength = 50
maxNameLength = 80
maxAddressLength = 300

# ==================================================================


# GET ITEM NAME FUNCTION
def getItemName():
    while True:
        item = input("Please enter the name of your item: ").strip()

        # CHECK ITEMS LENGTH ISNT LARGER THAN MAX
        if (len(item) > maxItemLength):
            print(f"Item's name cannot be longer than {maxItemLength} characters.")
            print()

        # CHECK ITEMS LENGTH ISNT 0
        elif (len(item) == 0):
            print("Item's name cannot be 0 characters.")
            print()

        # RETURN IF OKAY
        else:
            return item


# GET PRICE FUNCTION
def getItemPrice():
    while True:
        try:
            price = float(input("Please enter the price of your item: ").strip())
            price = round(price, 2)

            # CHECK PRICE ISNT LARGER THAN MAX
            if (price > maxPrice):
                print(f"Item cannot be worth more than ${maxPrice:.2f}.")
                print()

            # CHECK PRICE ISNT 0
            elif (price <= 0):
                print("Item cannot be worth $0 or less.")
                print()

            # RETURN IF OKAY
            else:
                return price

        except ValueError:
            print("Your inputted price is invalid! Please make sure to put in a decimal number.")
            print()


# GET QUANTITY FUNCTION
def getItemQuantity():
    while True:
        try:
            quantity = int(input("Please enter the quantity of items bought: ").strip())

            # CHECK QUANTITY ISNT LARGER THAN MAX
            if (quantity > maxQuantity):
                print(f"Quantity of items cannot exceed {maxQuantity}.")
                print()

            # CHECK PRICE ISNT 0
            elif (quantity <= 0):
                print("Quantity of items cannot be 0 or less.")
                print()

            # RETURN IF OKAY
            else:
                return quantity

        except ValueError:
            print("Your inputted quantity is invalid! Please make sure to put in a whole number.")
            print()


# GET NAME FUNCTION
def getCustomerName():
    while True:
        name = input("Please enter your name: ").strip()

        # CHECK NAME LENGTH ISNT LARGER THAN MAX
        if (len(name) > maxNameLength):
            print(f"Your name's length cannot be longer than {maxNameLength} characters.")
            print()

        # CHECK NAME LENGTH ISNT 0
        elif (len(name) <= 0):
            print("Your name field cannot be left empty.")
            print()

        # RETURN IF OKAY
        else:
            return name


# GET ADDRESS FUNCTION
def getCustomerAddress():
    while True:
        address = input("Please enter your address: ").strip()

        # CHECK ADDRESS LENGTH ISNT LARGER THAN MAX
        if (len(address) > maxAddressLength):
            print(f"Your address' length cannot be longer than {maxAddressLength} characters.")
            print()

        # CHECK ADDRESS LENGTH ISNT 0
        elif (len(address) <= 0):
            print("Your address field cannot be left empty.")
            print()

        # RETURN IF OKAY
        else:
            return address


# GET TOTAL FUNCTION
def getTotal(price, quantity):
    total = round(float((price * quantity * tax) + price * quantity), 2)
    return total

# ==================================================================


# START THE ACTUAL CODE
def main():
    print("**************************************")
    print("* Welcome to the Online Super Store! *")
    print("**************************************")
    print()

    # GET ALL INFORMATION FOR PURCHASE
    item = getItemName()
    price = getItemPrice()
    quantity = getItemQuantity()
    name = getCustomerName()
    address = getCustomerAddress()
    print()

    # CALCULATE THE CUSTOMER'S TOTAL
    total = getTotal(price, quantity)

    # RECEIPT HEADER
    print("********* Billing Information *********")
    print()

    # PRINT USER INFORMATION
    print(f"Contact name: {name}.")
    print(f"Address: {address}.")
    print(f"Item bought: {item}.")
    print(f"Item quantity: {quantity}.")
    print(f"Total before tax: ${(price*quantity):.2f}.")
    print()

    # PRINT TOTAL
    print(f"Thank you for shopping at the Online Super Store, {name}.")
    print(f"Your total for today is ${total:.2f}.")
    print()

    # CHECK IF USER IS SUPER SHOPPER
    print("Wondering if you were a super shopper today?")
    print(f"The minimum amount needed to be a super shopper is ${superShopper:.2f}.")

    if (total >= superShopper):
        print(f"You spent ${total:.2f}. Congrats, super shopper!")
    else:
        away = superShopper - total
        print(f"You spent ${total:.2f}. You were ${away:.2f} away from being a super shopper!")
    print()

    # THANK USER FOR USING
    print("**************************************")
    print("Thank you for shopping with us! Have a great day!")
    print("**************************************")

    # KEEP PROGRAM OPEN UNTIL ENTER HIT
    print()
    print()
    print()
    input("Please press the enter button to end the script. ")


if __name__ == "__main__":
    main()
