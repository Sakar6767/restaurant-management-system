import csv
from models import MenuItems

def save_menu(filename, menu_items):
    """Saves a list of MenuItem objects to a CSV file."""
    file = open(filename, "w", newline="", encoding="utf-8")
    writer = csv.writer(file)
    writer.writerow(["item_id", "name", "category", "price", "available"])

    for item in menu_items:
        writer.writerow([item.item_id, item.name, item.category, item.price, item.available])

    file.close()

def load_menu(filename):
    """Loads menu items from a CSV file into a list."""
    menu_items = []

    try:
        file = open(filename, "r", newline="", encoding="utf-8")
    except FileNotFoundError:
        return menu_items
    
    reader = csv.reader(file)

    line_count = 0
    for row in reader:
        if line_count == 0:
            line_count += 1
        else:
            item_id = int(row[0])
            name = row[1]
            category = row[2]
            price = float(row[3])

            if row[4] == "True":
                available = True
            else:
                available = False

            item = MenuItems(item_id, name, category, price, available)
            menu_items += [item]
            line_count += 1

    file.close()
    return menu_items