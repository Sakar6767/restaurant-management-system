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
    
    while True:
        try:
            table_number = int(input("Enter table number: "))
            if table_number <= 0:
                print("Table number must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for the table.")

    order = Order(1, table_number)

    while True:
        try:
            item_id = int(input("Enter item ID to add (0 to finish): "))
            if item_id < 0:
                print("Item ID cannot be negative.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number for the item ID.")
            continue

        if item_id == 0:
            break
        
        try:
            menu_item = restaurant.get_menu_item(item_id)
        except ValueError:
            print("Item not found.")
            continue
        
        if menu_item is None:
            print("Item not found.")
        elif not menu_item.available:
            print("Item is not available.")
        else:
            while True:
                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity <= 0:
                        print("Quantity must be greater than 0.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid number for the quantity.")

            order.add_item(menu_item, quantity)
            print("Added", quantity, "x", menu_item.name)

    bill = Bill(101, order)
    while True:
        paid = input("Mark bill as paid? (y/n): ").lower()
        if paid in ("y", "n"):
            if paid == "y":
                bill.mark_as_paid()
            break
        print("Please enter 'y' or 'n'.")

    receipt = bill.generate_receipt()
    print(receipt)

if __name__ == "__main__":
    main()
