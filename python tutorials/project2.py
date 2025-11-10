import time
import os

# ---------------------------
# Data: Restaurants and Menus
# ---------------------------
restaurants = {
    "Pizza Palace": {
        "Margherita Pizza": 119,
        "Pepperoni Pizza": 120,
        "Veggie Pizza": 220,
        "Garlic Bread": 180
    },
    "Burger Hub": {
        "Classic Burger": 799,
        "Cheese Burger": 849,
        "Veggie Burger": 749,
        "French Fries": 299,
        "Coke": 70
    },
    "Sushi World": {
        "California Roll": 199,
        "Spicy Tuna Roll": 129,
        "Salmon Sashimi": 1449,
        "Miso Soup": 399
    }
}

# ---------------------------
# Utility Functions
# ---------------------------
def divider():
    print("-" * 50)


def slow_print(text, delay=0.02):
    """Print text slowly for nice UX."""
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()


# ---------------------------
# Customer Info
# ---------------------------
def get_customer_info():
    print("\n🧾 Please provide your delivery details:")
    name = input("Full Name: ").strip()
    address = input("Delivery Address: ").strip()
    phone = input("Phone Number: ").strip()
    return {"name": name, "address": address, "phone": phone}


# ---------------------------
# Restaurant Selection
# ---------------------------
def choose_restaurant():
    while True:
        divider()
        print("🏙 Available Restaurants:")
        for i, name in enumerate(restaurants.keys(), start=1):
            print(f"{i}. {name}")
        divider()

        try:
            choice = int(input("Select a restaurant number: "))
            if 1 <= choice <= len(restaurants):
                selected = list(restaurants.keys())[choice - 1]
                slow_print(f"\n✅ You chose: {selected}")
                return selected
            else:
                print("❌ Invalid choice. Please select a valid restaurant.")
        except ValueError:
            print("❌ Please enter a valid number.")


# ---------------------------
# Take Order
# ---------------------------
def take_order(restaurant):
    menu = restaurants[restaurant]
    order = {}

    while True:
        divider()
        print(f"🍽 Menu - {restaurant}")
        for i, (item, price) in enumerate(menu.items(), start=1):
            print(f"{i}. {item} - ₹{price:.2f}")
        divider()

        choice = input("Enter item number to add to order (or 'done' to finish): ").lower()
        if choice == "done":
            break

        try:
            choice = int(choice)
            if 1 <= choice <= len(menu):
                item_name = list(menu.keys())[choice - 1]
                qty = int(input(f"Enter quantity for '{item_name}': "))
                if qty > 0:
                    order[item_name] = order.get(item_name, 0) + qty
                    print(f"✅ Added {qty} x {item_name}")
                else:
                    print("❌ Quantity must be greater than 0.")
            else:
                print("❌ Invalid item number.")
        except ValueError:
            print("❌ Please enter a valid item number or 'done'.")

    return order


# ---------------------------
# Reward System
# ---------------------------
FREE_DELIVERY_THRESHOLD = 50  # ✅ Reduced from 200 to 50 points

def load_rewards():
    rewards = {}
    if os.path.exists("rewards.txt"):
        with open("rewards.txt", "r") as f:
            for line in f:
                name, points = line.strip().split(":")
                rewards[name] = int(points)
    return rewards


def save_rewards(rewards):
    with open("rewards.txt", "w") as f:
        for name, points in rewards.items():
            f.write(f"{name}:{points}\n")


def update_rewards(customer, total):
    rewards = load_rewards()
    name = customer["name"]
    earned = int(total // 100 * 10)
    current_points = rewards.get(name, 0) + earned

    free_delivery = False
    if current_points >= FREE_DELIVERY_THRESHOLD:
        slow_print("🎉 Congratulations! You’ve earned FREE DELIVERY on this order!")
        free_delivery = True
        current_points -= FREE_DELIVERY_THRESHOLD  # Use up reward

    rewards[name] = current_points
    save_rewards(rewards)

    return earned, current_points, free_delivery


# ---------------------------
# Order Summary and Total
# ---------------------------
def show_summary(restaurant, order, customer):
    if not order:
        slow_print("\n❌ No items ordered. Order cancelled.")
        return

    divider()
    slow_print("\n🧾 ORDER SUMMARY")
    divider()

    menu = restaurants[restaurant]
    total = 0

    for item, qty in order.items():
        price = menu[item] * qty
        total += price
        print(f"{item:25} x {qty:<2} = ₹{price:.2f}")

    earned, points, free_delivery = update_rewards(customer, total)

    delivery_charge = 50 if not free_delivery else 0
    total += delivery_charge

    divider()
    print(f"Delivery Charge: ₹{delivery_charge}")
    print(f"Total Amount   : ₹{total:.2f}")
    divider()
    print(f"Customer Name  : {customer['name']}")
    print(f"Delivery Addr  : {customer['address']}")
    print(f"Contact No.    : {customer['phone']}")
    divider()
    print(f"⭐ You earned {earned} points this order!")
    print(f"🏆 Total Reward Points: {points}")
    divider()

    slow_print("\n🚚 Placing your order...", delay=0.05)
    time.sleep(1)
    slow_print("✅ Your order has been successfully placed!")
    slow_print("🍴 Thank you for choosing QUICK BITE!")


# ---------------------------
# Save Orders to File
# ---------------------------
def save_order(customer, restaurant, order):
    """Append order to a file for record."""
    with open("orders.txt", "a") as f:
        f.write(f"Customer: {customer['name']} | Phone: {customer['phone']}\n")
        f.write(f"Address: {customer['address']}\n")
        f.write(f"Restaurant: {restaurant}\n")
        for item, qty in order.items():
            f.write(f"  - {item} x {qty}\n")
        f.write("-" * 40 + "\n")
    print("\n💾 Order saved to 'orders.txt'.")


# ---------------------------
# Main Function
# ---------------------------
def main():
    slow_print("🍕 Welcome to QUICK BITE - Your Food, Faster! 🍔\n", delay=0.03)
    customer = get_customer_info()

    # Show user's current reward points (if any)
    rewards = load_rewards()
    points = rewards.get(customer["name"], 0)
    print(f"🎁 Current Reward Points: {points}\n")

    restaurant = choose_restaurant()
    order = take_order(restaurant)
    show_summary(restaurant, order, customer)
    if order:
        save_order(customer, restaurant, order)


# ---------------------------
# Run the Program
# ---------------------------
if __name__ == "__main__":
    main()

