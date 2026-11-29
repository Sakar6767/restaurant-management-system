class MenuItems:
    """Represents a single menu item in the restaurant."""

    def __init__(self, item_id, name, category, price, available = True):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.item_id = item_id
        self.name = name
        self.category = category
        self.price = price
        self.available = available

    def set_availability(self, status):
        """Update the availability status of the item."""
        self.available = status

    def update_price(self, new_price):
        """Update the price of the menu list."""
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        self.price = new_price

    def is_available(self):
        """Check if the menu item is currently available"""
        return self.available
    
    def to_dict(self):
        """Convert item attributes to dictionary for CSV storage."""
        return{
            "item_id": self.item_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "available": self.available,
        }


class Order:
    """Represents a customer order for a specific table."""

    def __init__(self, order_id, table_number):
        self.order_id = order_id
        self.table_number = table_number
        self.items = {} # MenuItem: quantity
        self.status = "open" # open, served, billed

    def add_item(self, item, quantity = 1):
        """Adds a menu item to the order."""
        if not item.is_available():
            raise ValueError(f"Item '{item.name}' is currently out of stock.")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if item in self.items:
            self.items[item] = self.items[item] + quantity
        else:
            self.items[item] = quantity

    def remove_item(self, item):
        """Removes a menu item completely from the order."""
        if item in self.items:
            self.items.pop(item)
        else:
            raise ValueError(f"Item '{item.name}' is not in the order.")
        
    def calculate_subtotal(self):
        """Calculates total price of items in the order before tax."""
        subtotal = 0
        for item, qty in self.items.items():
            subtotal = subtotal + (item.price * qty)
        return subtotal
    
    def update_status(self, new_status):
        """Updates the order status (open, served, billed)."""
        valid_statuses = ["open", "served", "billed"]
        if new_status not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of {valid_statuses}")
        self.status = new_status


class Bill:
    """Represents the final receipt/bill for an order."""

    def __init__(self, bill_id, order, tax_rate = 0.10, discount = 0):
        if tax_rate < 0 or discount < 0:
            raise ValueError("Tax rate and discount must be non-negative.")
        self.bill_id = bill_id
        self.order = order
        self.tax_rate = tax_rate
        self.discount = discount
        self.is_paid = False

    def calculate_tax(self):
        """Calculates tax amount based on order subtotal."""
        subtotal = self.order.calculate_subtotal()
        if subtotal > self.discount:
            return (subtotal - self.discount) * self.tax_rate
        return 0

    def calculate_total(self):
        """Calculates final payable total after tax and discount."""
        subtotal = self.order.calculate_subtotal()
        tax = self.calculate_tax()
        total = (subtotal - self.discount) + tax
        return total 
    
    def mark_as_paid(self):
        """Marks the bill as paid and finalize order status."""
        self.is_paid = True
        self.order.update_status("billed")

    def generate_receipt(self):
        """Returns a simple receipt for the bill."""
        subtotal = self.order.calculate_subtotal()
        tax = self.calculate_tax()
        total = self.calculate_total()

        if self.is_paid:
            status = "PAID"
        else:
            status = "UNPAID"

        lines = []
        lines.append("--- RECEIPT ---")
        lines.append("Bill ID:")
        lines.append(self.bill_id)
        lines.append("Table:")
        lines.append(self.order.table_number)
        lines.append("Items:")

        for item, qty in self.order.items.items():
            line_total = item.price * qty
            lines.append(item.name)
            lines.append(qty)
            lines.append(line_total)

        lines.append("Subtotal in euros:")
        lines.append(subtotal)
        lines.append("Discount in euros:")
        lines.append(self.discount)
        lines.append("Tax in euros:")
        lines.append(tax)
        lines.append("Total in euros:")
        lines.append(total)
        lines.append("Status:")
        lines.append(status) 

        text = ""
        for line in lines:
            text = text + f"{line}\n"
        return text

class Restaurant:
    """Main class managing menu, orders, and bills."""

    def __init__(self, name):
        self.name = name
        self.menu = {}   # item_id: MenuItem
        self.orders = {} # order_id: Order
        self.bills = {}  # bill_id: Bill

    def add_menu_item(self, item):
        """Adds a new item to the restaurant menu."""
        self.menu[item.item_id] = item

    def get_menu_item(self, item_id):
        """Fetch a menu item by ID."""
        if item_id not in self.menu:
            raise ValueError(f"Menu item '{item_id}' not found.")
        return self.menu[item_id]

    def create_order(self, order_id, table_number):
        """Create and register a new customer order."""
        if order_id in self.orders:
            raise ValueError(f"Order ID '{order_id}' already exists.")
        new_order = Order(order_id, table_number)
        self.orders[order_id] = new_order
        return new_order

    def generate_bill_for_order(self, bill_id, order_id, discount = 0):
        """Generates and stores a bill for an existing order."""
        if order_id not in self.orders:
            raise ValueError(f"Order '{order_id}' not found.")
        order = self.orders[order_id]
        bill = Bill(bill_id, order, discount = discount)
        self.bills[bill_id] = bill
        return bill       

        