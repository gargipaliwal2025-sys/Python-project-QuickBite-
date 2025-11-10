# ---------------------------------------------------------
# Project Title : QuickBite – Python-Based Food Ordering System
# Description   : A simple console application for ordering food.
# Author        : [Your Name]
# ---------------------------------------------------------

# Food menu (name : price)
menu = {
    1: ("Burger", 120),
    2: ("Pizza", 250),
    3: ("Pasta", 180),
    4: ("French Fries", 90),
    5: ("Cold Coffee", 70),
    6: ("Sandwich", 100)
}

# Global variables
cart = []             # list of tuples: (item_name, price)
reward_points = 0     # starts with 0 coins
FREE_DELIVERY_POINTS = 50
DELIVERY_CHARGE = 30


def show_menu():
    """Displays all available food items."""
    print("\n----- QUICKBITE MENU -----")
    for key, value in menu.items():
        print(f"{key}. {value[0]} - ₹{value[1]}")
    print("---------------------------")


def add_to_cart():
    """Lets user select an item from the menu."""
    try:
        choice = int(input("Enter the item number to add to cart (0 to stop): "))
        if choice == 0:
            return
        elif choice in menu:
            cart.append(menu[choice])
            print(f"{menu[choice][0]} added to cart!")
        else:
            print("Invalid choice! Please try again.")
        add_to_cart()  # recursive call for multiple selections
    except ValueError:
        print("Please enter a valid number.")
        add_to_cart()


def view_cart():
    """Displays all items currently in the cart."""
    if not cart:
        print("\nYour cart is empty!")
        return
    print("\n----- YOUR CART -----")
    total = 0
    for i, (name, price) in enumerate(cart, 1):
        print(f"{i}. {name} - ₹{price}")
        total += price
    print(f"Total (without delivery): ₹{total}")
    print("----------------------")


def place_order():
    """Finalizes the order and generates a bill."""
    global reward_points

    if not cart:
        print("\nYour cart is empty! Add some items first.")
        return

    view_cart()
    confirm = input("Do you want to place the order? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Order cancelled.")
        return

    total = sum(price for _, price in cart)

    # Reward system
    reward_points += 10
    print(f"\nYou earned 10 reward points! Total Points: {reward_points}")

    # Delivery charge handling
    if reward_points >= FREE_DELIVERY_POINTS:
        print("🎉 Congratulations! You got FREE delivery!")
        delivery_charge = 0
        reward_points -= FREE_DELIVERY_POINTS  # deduct used points
    else:
        delivery_charge = DELIVERY_CHARGE

    grand_total = total + delivery_charge

    print("\n----- FINAL BILL -----")
    for name, price in cart:
        print(f"{name} - ₹{price}")
    print(f"Delivery Charges: ₹{delivery_charge}")
    print(f"Grand Total: ₹{grand_total}")
    print("-----------------------")
    print("Thank you for ordering with QuickBite! 🍔")

    # Clear cart after order
    cart.clear()


def main():
    """Main program loop."""
    while True:
        print("\n====== QUICKBITE MAIN MENU ======")
        print("1. View Menu")
        print("2. Add Item to Cart")
        print("3. View Cart")
        print("4. Place Order")
        print("5. Exit")
        print("=================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            show_menu()
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            place_order()
        elif choice == "5":
            print("Thanks for visiting QuickBite! Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
