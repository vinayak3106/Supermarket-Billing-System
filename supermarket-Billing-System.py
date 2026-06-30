from datetime import datetime

name = input("Enter your name: ")

# LIST OF ITEMS
lists = '''
------------------ ITEMS AVAILABLE ------------------
Rice      Rs 20/kg
Sugar     Rs 30/kg
Salt      Rs 20/kg
Oil       Rs 80/liter
Paneer    Rs 110/kg
Maggi     Rs 50/packet
Boost     Rs 90/kg
Colgate   Rs 85/piece
-----------------------------------------------------
'''

# DECLARATION
price = 0
pricelist = []
totalprice = 0
gst = 0
finalamount = 0

# ITEMS WITH PRICES
items = {
    "rice": 20,
    "sugar": 30,
    "salt": 20,
    "oil": 80,
    "paneer": 110,
    "maggi": 50,
    "boost": 90,
    "colgate": 85
}

option = int(input("For list of items present in the shop press 1: "))

if option == 1:
    print(lists)

    while True:
        inp1 = int(input("Press 1 to buy items or 2 to exit: "))

        if inp1 == 2:
            break

        elif inp1 == 1:
            item = input("Enter item name: ").lower()

            if item in items:
                quantity = int(input("Enter quantity: "))

                price = quantity * items[item]

                pricelist.append((item, quantity, items[item], price))

                totalprice += price

            else:
                print("Sorry! Item is not available.")

        else:
            print("Invalid choice!")

    # Calculate GST
    if totalprice > 0:
        gst = totalprice * 5 / 100
        finalamount = totalprice + gst

if finalamount != 0:

    payment = input(
        "Mode of payment (cash / phonepay / googlepay): ").lower()

    if payment == "cash":
        print("You chose Cash.")
    elif payment == "phonepay":
        print("You chose PhonePe.")
    elif payment == "googlepay":
        print("You chose Google Pay.")
    else:
        print("Unknown payment method.")

    print("Payment Successful.")

    bill = input("Can I generate the bill? (yes/no): ").lower()

    if bill == "yes":

        print("\n")
        print("=" * 30, "K. NAGA RAMA  VINAYAK SUPERMARKET", "=" * 30)
        print(" " * 35, "Penakanametta")
        print("Customer Name :", name)
        print("Date :", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("-" * 80)

        print("{:<5}{:<20}{:<12}{:<10}{:<10}".format(
            "S.No", "Item", "Quantity", "Rate", "Amount"))

        print("-" * 80)

        for i, data in enumerate(pricelist, start=1):
            item, qty, rate, amount = data
            print("{:<5}{:<20}{:<12}{:<10}{:<10}".format(
                i, item.capitalize(), qty, rate, amount))

        print("-" * 80)

        print(f"{'Total Amount':<50} Rs {totalprice:.2f}")
        print(f"{'GST (5%)':<50} Rs {gst:.2f}")
        print("-" * 80)
        print(f"{'Final Amount':<50} Rs {finalamount:.2f}")
        print(f"{'Payment Mode':<50} {payment.capitalize()}")
        print("-" * 80)
        print(" " * 28 + "THANK YOU FOR VISITING")
        print(" " * 30 + "VISIT AGAIN")
        print("-" * 80)

else:
    print("No items were purchased.")