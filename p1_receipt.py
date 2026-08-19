name = input("Enter Customer Name: ")
contact = input("Enter Contact Number: ")
address = input("Enter Address: ")

print()

print("Product 1")
prod1 = input("Enter Product 1 Name: ")
price1 = float(input("Enter Price: "))
qty1 = int(input("Enter Quantity: "))
amount1 = price1 * qty1

print()

print("Product 2")
prod2 = input("Enter Product 2 Name: ")
price2 = float(input("Enter Price: "))
qty2 = int(input("Enter Quantity: "))
amount2 = price2 * qty2

print()

print("Product 3")
prod3 = input("Enter Product 3 Name: ")
price3 = float(input("Enter Price: "))
qty3 = int(input("Enter Quantity: "))
amount3 = price3 * qty3

print()

discount = float(input("Enter Discount (%): ")) 
subtotal = amount1 + amount2 + amount3
discount_amount =   subtotal * (discount / 100)
total = (subtotal - discount_amount)

print()


print("=========================================")
print()
print("              STORE RECEIPT              ")
print()
print("=========================================")

print()
print("Customer Name: ", name)
print("Contact Numeber: ", contact)
print("Address: ", address)
print()

print("-----------------------------------------")
print()
print("Product       Price       QTY      Amount")
print()
print("-----------------------------------------")

print()
 
print(prod1, "        ",price1, "     ",qty1, "     ",amount1)
print(prod2, "  ",price2, "     ",qty2, "      ",amount2)
print(prod3, "         ",price3, "     ",qty3, "      ",amount3)
 
print()
print("-----------------------------------------")
print()

print("Subtotal                          ", subtotal)
print("Discount (10%)                      ", discount)

print()
print("-----------------------------------------")
print() 

print("TOTAL                             ", total)

print()
print("=========================================")
print()

print("       THANK YOU FOR YOUR PURCHASE!      ")
print("            PLEASE COME AGAIN!           ")
print() 