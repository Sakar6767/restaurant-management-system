import csv
from models import MenuItems

def save_menu(filename, menu_items):
    """Saves a list of MenuItem objects to a CSV file."""
    file = open(filename, "w", newline="", encoding="utf-8")
    writer = csv.writer(file)
    writer.writerow(["name", "price", "category", "available"])

    for item in menu_items:
        writer.writerow([item.name, item.price, item.category, item.available])

    file.close()

def load_menu(filename):
    """Loads menu items from a CSV file into a list."""
    menu_items = []
    file = open(filename, "r", newline="", encoding="utf-8")
    reader = csv.reader(file)

    line_count = 0
    for row in reader:
        if line_count == 0:
            line_count += 1
        else:
            name = row[0]
            price = row[1]
            category = row[2]

            if row[3] == "True":
                available = True
            else:
                available = False

            item = MenuItems(name, price, category, available)
            menu_items += [item]
            line_count += 1

    file.close()
    return menu_items