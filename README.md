# Restaurant Management System

A Python application for managing a restaurant menu, taking table orders, generating bills, and persisting menu data with CSV files.

# Purpose
Built for the B100A Python Programming individual project, this system demonstrates object-oriented modeling, file input/output, modular code organization, and interactive console workflows using Python's standard library.

# Key Features
- Menu Management: Displays menu items with ID, name, category, price, and availability status.
- CSV Persistence: Loads existing menu data from `menu.csv` on startup or generates a default menu automatically if the file is not present yet.
- Interactive Order and Billing: Takes the user input for a table number, item IDs, quantities (looping until `0` is entered), and payment confirmation (`y`/`n`), then prints a formatted receipt.

# Project Files
- `main.py` — Entry point that loads/initializes the menu, runs the interactive order loop, and prints the bill receipt.
- `models.py` — Core domain classes (`MenuItems`, `Order`, `Bill`, and `Restaurant`) and business logic.
- `storage.py` — CSV reading and writing functions (`load_menu` and `save_menu`) with type casting.
- `README.md` — Project overview, setup steps, usage example, and file summary.

# Installation and Execution
1. Make sure **Python 3** is installed on your machine.
2. Clone or download the repository and open a terminal in the project folder.
3. Run the program:
   ```bash
   python main.py