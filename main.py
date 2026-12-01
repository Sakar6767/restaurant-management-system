from models import MenuItems, Order, Bill, Restaurant
from storage import save_menu, load_menu

def create_default_menu():
    """Creates a starter list of menu when no CSV menu exists yet."""
    items = []
    items += [MenuItems(1, "Garlic Bread", "Starter", 4, True)]
    items += [MenuItems(2, "Tomato Soup", "Starter", 5, True)]
    items += [MenuItems(3, "Margherita Pizza", "Main", 10, True)]
    items += [MenuItems(4, "Pepperoni Pizza", "Main", 12, True)]
    items += [MenuItems(5, "Grilled Chicken Pasta", "Main", 13, True)]
    items += [MenuItems(6, "Veg Burger", "Main", 8, True)]
    items += [MenuItems(7, "French Fries", "Side", 4, True)]
    items += [MenuItems(8, "Salad", "Side", 4, True)]
    items += [MenuItems(9, "Lemonade", "Drink", 3, True)]
    items += [MenuItems(10, "Iced Tea", "Drink", 3, True)]
    items += [MenuItems(11, "Espresso", "Drink", 2, True)]
    items += [MenuItems(12, "Chocolate Cake", "Dessert", 5, True)]
    return items

def print_menu(menu_dict):
    """Displays all menu items clearly."""
    if len(menu_dict) == 0:
        print("No menu items available.")
    else:
        print("MENU")
        for item in menu_dict.values():
            if item.available:
                status = "Available"
            else:
                status = "Not Available"
            print(f"[{item.item_id}] {item.name}")
            print("Category:", item.category)
            print("Price in euros:", item.price)
            print("Status:", status)

def main():
    menu_file = "menu.csv"
    menu_items = load_menu(menu_file)

    if len(menu_items) == 0:
        menu_items = create_default_menu()
        save_menu(menu_file, menu_items)

    restaurant = Restaurant("Restaurant")
    for item in menu_items:
        restaurant.add_menu_item(item)

    print("Welcome to", restaurant.name)
    print_menu(restaurant.menu)

    table_number = int(input("Enter table number: "))
    order = Order(1, table_number)

    while True:
        item_id = int(input("Enter item ID to add (0 to finish): "))
        if item_id == 0:
            break

        menu_item = restaurant.get_menu_item(item_id)
        if menu_item is None:
            print("Item not found.")
        elif not menu_item.available:
            print("Item is not available.")
        else:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                order.add_item(menu_item, quantity)
                print("Added", quantity, "x", menu_item.name)
            else:
                print("Quantity must be greater than 0.")

    bill = Bill(101, order)
    paid = input("Mark bill as paid? (y/n): ").lower()
    if paid == "y":
        bill.mark_as_paid()

    receipt = bill.generate_receipt()
    print(receipt)

main()
