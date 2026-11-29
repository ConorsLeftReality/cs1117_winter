"""

   ▄▄▄▄    ▄▄▄▄▄▄      ▄▄▄▄     ▄▄▄▄▄▄   ▄▄▄  ▄▄▄    ▄▄▄▄   
 ▄█▀▀▀▀█   ██▀▀▀▀██   ██▀▀██    ▀▀██▀▀   ███  ███  ▄█▀▀▀▀█  
 ██▄       ██    ██  ██    ██     ██     ████████  ██▄      
  ▀████▄   ███████   ██    ██     ██     ██ ██ ██   ▀████▄  
      ▀██  ██    ██  ██    ██     ██     ██ ▀▀ ██       ▀██ 
 █▄▄▄▄▄█▀  ██▄▄▄▄██   ██▄▄██    ▄▄██▄▄   ██    ██  █▄▄▄▄▄█▀ 
  ▀▀▀▀▀    ▀▀▀▀▀▀▀     ▀▀▀▀     ▀▀▀▀▀▀   ▀▀    ▀▀   ▀▀▀▀▀   
                                                            
 =========================================================
   Small Business Order and Inventory Management System.
 =========================================================

Credit: https://patorjk.com/software/taag/#p=display&f=Mono+12

"""

""" 
==========================================================================================================
    INFORMATION
========================================================================================================== 

!!! These data structures will be used in both of our work, so just use these as reference !!!

## File Locations
PRODUCTS_FILE = "products.csv"
SALES_FILE = "sales.csv"

## CSV column order
PRODUCT_FIELDS = ["product_id", "name", "category", "price", "stock", "reorder_level"]
SALES_FIELDS = ["order_id", "customer", "product_id", "product_name", "quantity", "unit_price",
                "line_total", "subtotal", "discount_rate", "discount_amount", "delivery_charge", "final_amount"]

# products: This is the dictionary returned by load_products()
products = {
    "P001": {"name": "Wireless Mouse", "category": "Electronics", "price": 19.99, "stock": 25, "reorder_level": 5},
}

# sales: This is the list returned by load_sales(), one dict per row of sales.csv
sales = [
    {"order_id": "O001", "customer": "Ann", "product_id": "P008", "product_name": "Headphones",
     "quantity": 2, "unit_price": 59.99, "line_total": 119.98, "subtotal": 119.98,
     "discount_rate": 0.1, "discount_amount": 12.0, "delivery_charge": 4.5, "final_amount": 112.48},
]

# shopping_basket: This is a list of tuples (pid, name, quantity, unit_price)
shopping_basket = [("P008", "Headphones", 2, 59.99)]

# totals: This is a tuple returned by order_calculations()
# (subtotal, discount_rate, discount_amount, delivery_charge, final_amount)
totals = (119.98, 0.1, 12.0, 4.5, 112.48)

# categories: This is a set returned by initialise_categories()
categories = {"Electronics", "Accessories", "Office Supplies", "Furniture"}

"""

""" 
==========================================================================================================
    Module Imports
========================================================================================================== """

import os   # Extras/clearscreen
import csv  # FR-09
import math # FR-04
import sys  # FR-10

""" 
==========================================================================================================
    Functions
========================================================================================================== 

# FR-01
## product_inventory_management( products, categories )
## collect_all_pid( products )
## next_product_id( products )
## add_product( products, categories )
## modify_product( products )
## display_product_by_pid( products, inputted_pid )
## reorder_warn( products )

# FR-02
## inventory_reporting( products )
## total_products( products )
## total_units_stocked( products )
## total_inventory_value( products )
## average_product_value( products )
## most_expensive_product( products )
## cheapest_product( products )

# FR-03
## customer_order_management( products )
## request_customer_name()
## select_product( products )
## find_available_products( products )
## select_item( products, available_products, list_start=0, recursion_counter=0 )
## select_item_by_pid( products )
## request_quantity( products, pid, shopping_basket )
## add_to_shopping_basket( products, shopping_basket, pid, quantity )
## continue_order_check()

# FR-04
## order_calculations( shopping_basket )
## calculate_subtotal( shopping_basket )
## calculate_discount_rate( subtotal )
## calculate_discount_amount( subtotal, discount_rate )
## calculate_delivery( shopping_basket, subtotal )
## calculate_final_amount( subtotal, discount_amount, delivery )

# FR-05
## inventory_updates( products, customer, shopping_basket, totals )
## generate_order_id( csv_name )
## summary_and_confirm_order( order_id, customer, products, shopping_basket, totals )
## update_inventory( products, order_id, customer, totals, shopping_basket )
## display_receipt( order_id, customer, shopping_basket, totals )

# FR-06
## sales_history( sales )
## display_all_orders( sales )
## display_order_by_id( sales, order_id )

# FR-07
## sales_reporting( products, sales )
## total_orders( sales )
## total_units_sold( sales )
## revenue_before_discounts( sales )
## total_discounts( sales )
## total_delivery_charges( sales )
## total_revenue_received( sales )
## most_purchased_product( sales )
## highest_revenue_product( sales )
## never_sold_products( products, sales )

# FR-08
## category_management( categories, products )
## initialise_categories( products )
## display_categories( categories )
## add_category( categories, name )
## category_exists( categories, name )
## products_in_category( products, category )
## category_report( categories, products )

# FR-09
## load_products( csv_name )
## save_products( products, csv_name )
## load_sales( csv_name )
## append_sale( order_id, customer, shopping_basket, totals, csv_name )
## initialise_files()

# FR-10
## main()
## display_menu()
## get_valid_int( prompt, min_value, max_value )
## get_valid_float( prompt, min_value, max_value=None )
## get_valid_confirmation( prompt )
## get_non_empty_string( prompt )

# Additional Functions
## clearscreen()

==========================================================================================================
"""

## Write Functions here, divide each FR with the divider below (between this and main()) 

"""
=======================================================================================================
===============================================  FR-XX  ===============================================
=======================================================================================================
"""


"""
=======================================================================================================
===============================================  FR-01  ===============================================
=======================================================================================================
"""

def collect_all_pid(products):
    """Returns sorted list of every products ID"""
    return sorted(products.keys())

def next_product_id(products):
    """
    Works out the next free product ID by taking the highest P number in use
    and adding 1, e.g. P008 -> P009. IDs that aren't P + digits are ignored.

    Args:
        products (dict): all products, keyed by PID

    Returns:
        str: the suggested ID, e.g. "P009"
    """
    highest = 0
    for pid in products:
        if pid.startswith("P") and pid[1:].isdigit():
            highest = max(highest, int(pid[1:]))
    return f"P{highest + 1:03d}"

def print_product_header():
    """print the column headings used when listing products"""
    print(f"{'ID':<6}{'Name':<16}{'Category':<16}{'Price':>8} {'Stock':<6}Reorder")
    print("=" * 60)    

def display_product_by_pid(products, inputted_pid):
    """Print one product in one line
    Returns:
        True if the product was found, otherwise False
    """
    product = products.get(inputted_pid)
    if product is None:
        print("Product not found")
        return False
    print(f"{inputted_pid:<6}{product['name']:<16}{product['category']:<16}{product['price']:>8.2f} {product['stock']:<6}{product['reorder_level']}")

    return True

def display_all_products(products):
    """print every product in the inventory"""
    if not products:
        print("No products in inventory")
        return
    print_product_header()
    for pid in collect_all_pid(products):
        display_product_by_pid(products, pid)

def find_category(categories, name):
    """Return the stored spelling of a category or none"""
    for category in categories:
        if category.lower() == name.strip().lower():
            return category
    return None

def add_product(products, categories):
    """Check for the details of a new product then saves it"""
    print("\n=== Add a new product ===")
    suggested_pid = next_product_id(products)
    while True:
        print(f"Please enter a unique product ID, or press ENTER to use {suggested_pid}", end=" ")
        pid = input(">>> ").strip().upper()
        if pid == "":
            pid = suggested_pid
        if pid in products:
            print("Product ID already exists")
        elif "," in pid or " " in pid:
            print("Product ID can't contain a comma or a space, please try again")
        else:
            break
    while True:
        name = get_non_empty_string("Please enter a product name: ")
        if "," in name:
            print("Product name can't contain a comma, please try again")
        else:
            break
    while True:
        category_input = get_non_empty_string("Please enter a non empty category: ")
        category= find_category(categories, category_input)
        if category is not None:
            break
        print("Category not found, add it in Product Category Management first")
    price= get_valid_float("Unit price: ", 0, None)
    stock = get_valid_int("Stock amount: ", 0, None)
    reorder_level = get_valid_int("Reorder level: ", 0, None)
    products[pid] = {"name": name,"category": category,"price": round(price, 2), "stock": stock, "reorder_level": reorder_level,}

    if save_products(products, PRODUCTS_FILE):
        print(f"Product {pid} has been added.")

def modify_product(products):
    """Let the user change a product's price or stock, then confirm and save."""
    print("\n=== Modify Product ===")
    pid = get_non_empty_string("Enter product ID: ").upper()
    if not display_product_by_pid(products, pid):
        return
    print("1. Update price\n2. Update stock quantity\n0. Cancel")
    choice = get_valid_int("Choose what to modify: ", 0, 2)
    match choice:
        case 1:
            new_value = round(get_valid_float("New price: ", 0, None), 2)
            field, description = "price", f"price to {new_value}"
        case 2:
            new_value = get_valid_int("New stock quantity: ", 0, None)
            field, description = "stock", f"stock to {new_value}"
        case _:
            print("Cancelled.")
            return
    while True:
        answer = input(f"Change {products[pid]['name']} {description}? (Y/N): ").strip().lower()
        match answer:
            case "y" | "yes":
                products[pid][field] = new_value
                if save_products(products, PRODUCTS_FILE):
                    print("Product updated")
                    break
            case "n" | "no":
                print("Modification cancelled") 
                break   
            case _:
                print("Invalid choice, please enter Y or N")

def reorder_warn(products):
    """print every product whose stock is at or below its reorder level"""
    low_stock = []
    for pid in collect_all_pid(products):
        if products[pid]["stock"] <= products[pid]["reorder_level"]:
            low_stock.append(pid)
    if not low_stock:
        print("No products have low stock")
        return low_stock
    print_product_header()
    for pid in low_stock:
        display_product_by_pid(products, pid)
    return low_stock

def product_inventory_management(products, categories):
    """ The product inventory sub menu (FR-01)"""
    while True:
        print("\n=== Product Inventory ===")
        print("1. Display all products")
        print("2. Search for a product")
        print("3. Add a new product")
        print("4. Update price or stock")
        print("5. Show products below reorder level")
        print("0. Back to main menu")
        choice = input("Please select an option: ").strip()
        
        clearscreen()
        match choice:
            case "1":
                display_all_products(products)
            case "2":
                pid = get_non_empty_string("Enter product ID: ").upper()
                if pid in products:
                    print_product_header()
                display_product_by_pid(products, pid)
            case "3":
                add_product(products, categories)
            case "4":
                modify_product(products)
            case "5":
                reorder_warn(products)
            case "0":
                return
            case _:
                print("Invalid option, please enter 0-5")
                
"""
=======================================================================================================
===============================================  FR-02  ===============================================
=======================================================================================================
"""

# FR-02
## inventory_reporting( products )
## total_products( products )
## total_units_stocked( products )
## total_inventory_value( products )
## average_product_value( products )
## most_expensive_product( products )
## cheapest_product( products )

def total_products(products):
    """Returns the number of unique products"""
    return len(products)

def total_units_stocked(products):
    """Returns the total number of units in stock across all product"""
    total_quantity = 0
    for product in products.values():
        total_quantity += product["stock"]
    return total_quantity

def total_inventory_value(products):
    """Return the sum of the price times stock of each product"""
    total_value = 0.0
    for product in products.values():
            total_value += product["price"] * product["stock"]
    return total_value

def average_product_value(products):
    """Return the average unit price"""
    total_value = 0
    unique_products = 0
    for product in products.values():
        total_value += product["price"]
        unique_products += 1
    if unique_products == 0:
        return 0.0
    return total_value/unique_products

def most_expensive_product(products):
    """Return the most expensive product's ID"""
    most_pid = None
    most_price = None
    for pid, product in products.items():
        if most_price is None or product["price"] > most_price:
            most_pid, most_price = pid, product["price"]
    if most_pid is not None:
        display_product_by_pid(products, most_pid)
    return most_pid

def most_cheap_product(products):
    """Return the most cheap product's ID"""
    most_pid = None
    most_price = None
    for pid, product in products.items():
        if most_price is None or product["price"] < most_price:
            most_pid, most_price = pid, product["price"]
    if most_pid is not None:
        display_product_by_pid(products, most_pid)
    return most_pid

def inventory_reporting(products):
    """prints the full inventory report (FR-02)"""
    print("\n" + "=" * 60)
    print("Inventory report")
    print("=" * 60)
    if not products:
        print("No products in inventory")
        return
    print(f"Total number of products : {total_products(products)}")
    print(f"Total units in stock     : {total_units_stocked(products)}")
    print(f"Total inventory value    : €{total_inventory_value(products):.2f}")
    print(f"Average product price    : €{average_product_value(products):.2f}")
    print("\n\nMost expensive product:\n")
    print_product_header()
    most_expensive_product(products)
    print("\n\nCheapest product:\n")
    print_product_header()
    most_cheap_product(products)
    print("\n\nProducts requiring replenishment:\n")
    reorder_warn(products)

"""
=======================================================================================================
===============================================  FR-03  ===============================================
=======================================================================================================
"""

def customer_order_management(products):
    """
    Main function for FR-03. Gets the customer name, then keeps looping through
    picking a product, picking a quantity and adding it to the basket until the
    user finishes or cancels. Finishing sends the basket on to FR-04 and FR-05.
    Nothing gets saved to the CSVs until the order is confirmed in FR-05.

    Args:
        products (dict): all products, keyed by PID

    Returns:
    """
    
    
    ## Welcome user
    print("================= Customer Order Management ================")
    
    name_confirmed = False
    shopping_basket = []
    
    ## Collect Customer name
    while not name_confirmed:
        name = request_customer_name()
        name_confirmed = get_valid_confirmation(f"Is {name} the correct name?")
    
    # Create a loop to add multiple items to an order
    order_finished = False
    while not order_finished:
        
        ## Clear past graphics
        clearscreen()
            
        # Select a product
        selected_pid = select_product(products)
        if selected_pid is None:
            print("Order cancelled, there is nothing in stock to sell.")
            return None

        # Choose a quantity
        quantity = request_quantity(products, selected_pid, shopping_basket)
        
        # Add to shopping basket
        if quantity > 0:
            add_to_shopping_basket(products, shopping_basket, selected_pid, quantity)
        
        order_status = continue_order_check()
        
        match order_status:
            case 1:
                continue
            case 2:
                order_finished = True
                # Calculate totals
                totals = order_calculations(shopping_basket)
                # Inventory system handoff
                inventory_updates(products, name, shopping_basket, totals)
                
            case 3:
                order_finished = True
                print("Order cancelled, no stock or sales records were changed.")
                return None

def request_customer_name():
    """
    Asks for the customer's name. Can't be empty. This gets passed through to
    FR-05 so it's saved with the order for FR-06.

    Args:

    Returns:
        str: the customer's name
    """
    
    while True:
        name = get_non_empty_string("Enter Customer Name")
        if "," in name:
            print("Customer name can't contain a comma, please try again")
        else:
            break

    return name

def select_product(products):
    """
    Whole process for picking a product. Gets the products that are in stock,
    then lets the user pick one from the list or by typing the PID.

    Args:
        products (dict): all products, keyed by PID

    Returns:
        str: PID of the chosen product, or None if nothing is in stock
    """
    
    # Find all available products
    available_products = find_available_products(products)
    
    # Make the user select an item
    selection = select_item(products, available_products, 0, 0)
    
    return selection

def find_available_products(products):
    """
    Goes through the products dictionary and keeps every product with stock above 0.

    Args:
        products (dict): all products, keyed by PID

    Returns:
        list: product dictionaries that have at least 1 in stock
    """

    available_products = []
    for pid, product in products.items():
        if product["stock"] > 0:
            available_products.append(product)
        
    return available_products

def select_item(products, available_products, list_start=0, recursion_counter=0):
    """
    Shows 8 products at a time and asks the user to pick one. 1-8 picks a product,
    9 goes to the next page (only shown if there is one) and 0 lets you type a PID.
    Anything else just shows the same page again.

    Args:
        products (dict): all products, keyed by PID
        available_products (list): in-stock products from find_available_products()
        list_start (int): where this page starts in the list (0, 8, 16...)
        recursion_counter (int): how many times this has been called for one pick

    Returns:
        str: PID of the chosen product, or None if there's nothing to show
    """
    
    ## (1) Processing
    
    page_size = 8
    
    available_products_snippet = available_products[list_start:list_start + page_size]
    
    human_readable_product_description_list = []
    for number, product in enumerate(available_products_snippet, start=1):
        # All details required for a customer, leaving out
        # reorder level because a customer doesnt need to know it
        human_readable_product_description = (
            f"{number}. {product['name']} | Category: {product['category']} "
            f"| Price: {product['price']:.2f} | Stock: {product['stock']}"
        )
        
        human_readable_product_description_list.append(human_readable_product_description)
    
    ## (2) Displaying
    print("================= Customer Order Management ================")
    print("=======================  Select Item  ======================")

    if not available_products_snippet:
        print("No products are available right now.")
        return None

    for human_readable_product_description in human_readable_product_description_list:
        print(human_readable_product_description)
    
    # Check if theres another page to display to people
    has_next_page = list_start + 8 < len(available_products)
    if has_next_page:
        print("9. Next 8 products")
    
    # Offer a manual PID input    
    print("0. Manually enter Product ID")
    
    selection = get_valid_int("Enter a valid menu selection", 0, 9)
    
    match selection:
        case n if 1 <= n <= len(available_products_snippet):
            selected_product = available_products_snippet[(selection-1)]
            for pid, details in products.items():
                if details is selected_product:
                    return pid
        case 9 if has_next_page:
            return select_item(products, available_products, list_start+8, recursion_counter+1)
        case 0:
            return select_item_by_pid(products)
        case _:
            print("There is no product with that number on this page.")
            return select_item(products, available_products, list_start, recursion_counter + 1)
            
def select_item_by_pid(products):
    """
    Used when 0 is picked in select_item(). Keeps asking for a PID until it's
    one that exists and is in stock.

    Args:
        products (dict): all products, keyed by PID

    Returns:
        str: a valid, in-stock PID
    """

    while True:
        pid = get_non_empty_string("Enter a valid Product ID").strip().upper()

        if pid not in products:
            print("Not a valid Product ID")
        elif products[pid]["stock"] <= 0:
            print("Sorry, that product is out of stock")
        else:
            return pid

def request_quantity(products, selected_pid, shopping_basket):
    """
    Shows how much of the product is left and asks how many the customer wants.
    Takes off whatever is already in the basket first, so you can't order more
    than the store has (BR-05). If it's all in the basket already, returns 0.

    Args:
        products (dict): all products, keyed by PID
        selected_pid (str): PID of the chosen product
        shopping_basket (list): (pid, name, quantity, unit_price) tuples

    Returns:
        int: quantity between 1 and what's left, or 0 if there's none left
    """

    product = products[selected_pid]
    stock_in_basket = 0
    for item in shopping_basket:
        if item[0] == selected_pid:
            stock_in_basket = item[2]
    
    available_stock_levels = product["stock"] - stock_in_basket
    if available_stock_levels <= 0:
        print("All available stock of this product is already in the basket.")
        return 0
    quantity = get_valid_int(f"Available stock levels: {available_stock_levels}, enter quantity required", 1, available_stock_levels)
    
    return quantity

def add_to_shopping_basket(products, shopping_basket, selected_pid, quantity):
    """
    Makes a (pid, name, quantity, unit_price) tuple and adds it to the basket.
    If that product is already in there, the quantities get merged into one entry.

    Args:
        products (dict): all products, keyed by PID
        shopping_basket (list): (pid, name, quantity, unit_price) tuples
        selected_pid (str): PID from select_item()
        quantity (int): quantity from request_quantity()

    Returns:
        list: the updated basket
    """
    
    # Tracker to state whether we are adding quantity of 2 items together or not
    merge_add = False
    
    # Check if this PID is already in the list
    for item in shopping_basket:
        if item[0] == selected_pid:
            index = shopping_basket.index(item)
            merge_add = True # This PID is already in the shopping basket
    
    # If item is not already in shopping basket, just plain append.
    if merge_add == False:    
        product_name        = products[selected_pid]["name"]
        product_unit_price  = products[selected_pid]["price"]
        
        shopping_basket_entry = (selected_pid, product_name, quantity, product_unit_price)        
        
        shopping_basket.append(shopping_basket_entry)
    
    # If item is already in the shopping basket, merge quantity and then append.
    else:
        quantity_merged = quantity + shopping_basket[index][2] # Update quantity so its the quantity of new entry and the old entry
        shopping_basket.pop(index) # Delete the old entry
        
        product_name        = products[selected_pid]["name"]
        product_unit_price  = products[selected_pid]["price"]
                
        shopping_basket_entry = (selected_pid, product_name, quantity_merged, product_unit_price)        
        
        shopping_basket.append(shopping_basket_entry)
        
    return shopping_basket

def continue_order_check():
    """
    Asks if the user wants to keep adding, finish or cancel. The answer is what
    ends the loop in customer_order_management().

    Args:

    Returns:
        int: 1 = add more, 2 = checkout, 3 = cancel
    """

    print("1. Continue and add more items to shopping basket.")
    print("2. Finish and continue to checkout.")
    print("3. Cancel and stop order.")
    
    result = get_valid_int("Select a valid option",1,3)
    
    return result

"""
=======================================================================================================
===============================================  FR-04  ===============================================
=======================================================================================================
"""

def order_calculations(shopping_basket):
    """
    Main function for FR-04. Works out the subtotal, discount, delivery and
    final amount for the order.

    Args:
        shopping_basket (list): (pid, name, quantity, unit_price) tuples, can't be empty

    Returns:
        tuple: (subtotal, discount_rate, discount_amount, delivery_charge, final_amount)
    """
    
    subtotal        = calculate_subtotal(shopping_basket)
    discount_rate   = calculate_discount_rate(subtotal)
    discount_amount = calculate_discount_amount(subtotal,discount_rate)
    delivery_charge = calculate_delivery(shopping_basket,subtotal)
    final_amount    = calculate_final_amount(subtotal,discount_amount,delivery_charge) 
    
    totals = (subtotal, discount_rate, discount_amount, delivery_charge, final_amount)
    
    return totals

def calculate_subtotal(shopping_basket):
    """
    Adds up quantity x unit price for every item in the basket.

    Args:
        shopping_basket (list): (pid, name, quantity, unit_price) tuples

    Returns:
        float: subtotal, to 2 decimal places
    """
    subtotal = 0.00
    for item in shopping_basket:
        quantity    = item[2]
        unit_price  = item[3]
        subtotal    += (unit_price*quantity)
    
    return round(subtotal, 2)

def calculate_discount_rate(subtotal):
    """
    Picks the discount rate based on the subtotal (BR-08):
    under €50 = 0%, €50-99.99 = 5%, €100-199.99 = 10%, €200+ = 15%

    Args:
        subtotal (float): order subtotal

    Returns:
        float: rate between 0 and 1, e.g. 0.1 for 10%
    """
    if subtotal < 50:
        discount_rate = 0
    elif subtotal < 100:
        discount_rate = 0.05
    elif subtotal < 200:
        discount_rate = 0.10
    else:
        discount_rate = 0.15
        
    return discount_rate

def calculate_discount_amount(subtotal,discount_rate):
    """
    Subtotal x discount rate.

    Args:
        subtotal (float): order subtotal
        discount_rate (float): rate from calculate_discount_rate()

    Returns:
        float: discount in euro, to 2 decimal places
    """
    discount_amount = subtotal * discount_rate
    
    return round(discount_amount, 2)

def calculate_delivery(shopping_basket,subtotal):
    """
    Works out delivery (BR-09). €4.50 per parcel, max 5 units per parcel, so
    parcels = total units / 5 rounded up. Free if the subtotal is €150 or more.

    Args:
        shopping_basket (list): (pid, name, quantity, unit_price) tuples
        subtotal (float): order subtotal

    Returns:
        float: delivery charge, to 2 decimal places
    """
    if subtotal < 150:
        items = 0
        for item in shopping_basket:
            items += item[2]
        parcels = int(math.ceil(items/5))
        delivery_cost = parcels * 4.50
    elif subtotal >= 150:
        delivery_cost = 0
        
    return round(delivery_cost, 2)

def calculate_final_amount(subtotal,discount_amount,delivery_charge):
    """
    Subtotal - discount + delivery (BR-10).

    Args:
        subtotal (float): order subtotal
        discount_amount (float): from calculate_discount_amount()
        delivery_charge (float): from calculate_delivery()

    Returns:
        float: final amount, to 2 decimal places
    """
    final_amount = subtotal - discount_amount + delivery_charge
    
    return round(final_amount, 2)

"""
=======================================================================================================
===============================================  FR-05  ===============================================
=======================================================================================================
"""

def inventory_updates(products, customer, shopping_basket, totals):
    """
    Main function for FR-05. Gets the next order ID, then shows the summary and
    asks to confirm. Stock and sales only change if the order is confirmed.

    Args:
        products (dict): all products, keyed by PID
        customer (str): customer name from FR-03
        shopping_basket (list): basket from FR-03
        totals (tuple): totals from FR-04

    Returns:
    """

    # Find the next unique OID
    unique_oid = generate_order_id(SALES_FILE)

    # Show itemised summary of order and ask to confirm or cancel. On confirmation, handle the rest
    summary_and_confirm_order(unique_oid, customer, products, shopping_basket, totals)

def generate_order_id(sales_csv):
    """
    Gets the next order ID by taking the last one in sales.csv and adding 1.
    Starts at O001 if there aren't any orders yet.

    Args:
        sales_csv (str): path to sales.csv

    Returns:
        str: next order ID, e.g. 'O002'
    """

    with open(sales_csv, "r", encoding="utf-8-sig") as sales_infile:

        # Go through each row and keep the last order ID
        latest_oid = ""
        for row in sales_infile:
            row = row.strip() # Clean "\n" from row

            if row == "" or row.startswith("order_id,"):
                continue
            else:
                row = row.split(",")
                # Only use IDs that look like O + digits, so a bad row can't crash this
                if row[0].startswith("O") and row[0][1:].isdigit():
                    latest_oid = row[0]
        
        if latest_oid == "":
            return "O001"
        return f"O{int(latest_oid[1:]) + 1:03d}"
 
def summary_and_confirm_order(order_id, customer, products, shopping_basket, totals):
    """
    Prints the order summary (customer, order ID, items, subtotal, discount,
    delivery, total) as UNPAID and asks to confirm. If yes, updates the stock and
    files with update_inventory() and shows the receipt. If no, nothing changes.

    Args:
        order_id (str): from generate_order_id()
        customer (str): customer name
        products (dict): all products, keyed by PID
        shopping_basket (list): (pid, name, quantity, unit_price) tuples
        totals (tuple): totals from FR-04

    Returns:
    """
    
    clearscreen()
    print("============================================================")
    print("======================  Order Summary  =====================")
    print("============================================================")
    print("")
    
    # subtotal, discount % and amount, delivery, final amount
    ## Display order summary information
    print(f"Customer: {customer}")
    print("-" * 60)
    print(f"Order ID: {order_id}")
    print("-" * 60)
    
    ## Print Items
    for item in shopping_basket:
        print(f"{item[1]:<46}{f'€{item[3]*item[2]:.2f}':>14}")
    
    ## Print Order Calculations
    print("-" * 60)
    print(f"{'TOTAL':<46}{f'€{totals[4]:.2f}':>14}")
    print(f"{'PAYMENT STATUS':<46}{'UNPAID':>14}")
    print(f"{'Subtotal':<46}{f'€{totals[0]:.2f}':>14}")
    print(f"{'Discount Rate':<46}{f'{totals[1]*100:.0f}%':>14}")
    print(f"{'Discount Amount':<46}{f'€{totals[2]:.2f}':>14}")
    print(f"{'Delivery Rate':<46}{f'€{totals[3]:.2f}':>14}")
    print("-" * 60)
    
    continue_order = get_valid_confirmation("Finish order and pay?")
    
    if continue_order:
        # Update stock and both csvs
        update_inventory(products, order_id, customer, totals, shopping_basket)

        # Display receipt as "PAID"
        display_receipt(order_id, customer, shopping_basket, totals)
    else:
        print("Order cancelled, no stock or sales records were changed.")

def update_inventory(products, order_id, customer, totals, shopping_basket):
    """
    Only runs once the order is confirmed. Takes the bought quantities off the
    stock, saves products.csv and adds the order to sales.csv.
    (FRD has this as update_inventory(products, shopping_basket), but it needs
    the order details too since it saves the sale as well.)

    Args:
        products (dict): all products, keyed by PID
        order_id (str): from generate_order_id()
        customer (str): customer name
        totals (tuple): totals from FR-04
        shopping_basket (list): (pid, name, quantity, unit_price) tuples

    Returns:
    """

    for item in shopping_basket:
        products[item[0]]["stock"] -= item[2]
    save_products(products, PRODUCTS_FILE)

    # Write sales to file
    append_sale(order_id, customer, shopping_basket, totals, SALES_FILE)

def display_receipt(order_id, customer, shopping_basket, totals):
    """
    Prints the receipt. Same layout as the summary but marked PAID.

    Args:
        order_id (str): from generate_order_id()
        customer (str): customer name
        shopping_basket (list): (pid, name, quantity, unit_price) tuples
        totals (tuple): totals from FR-04

    Returns:
    """
        
    clearscreen()
    print("============================================================")
    print("=========================  RECEIPT  ========================")
    print("============================================================")
    print("")
    
    # subtotal, discount % and amount, delivery, final amount
    ## Display order summary information
    print(f"Customer: {customer}")
    print("-" * 60)
    print(f"Order ID: {order_id}")
    print("-" * 60)
    
    ## Print Items
    for item in shopping_basket:
        print(f"{item[1]:<46}{f'€{item[3]*item[2]:.2f}':>14}")
    
    ## Print Order Calculations
    print("-" * 60)
    print(f"{'TOTAL':<46}{f'€{totals[4]:.2f}':>14}")
    print(f"{'PAYMENT STATUS':<46}{'PAID':>14}")
    print(f"{'Subtotal':<46}{f'€{totals[0]:.2f}':>14}")
    print(f"{'Discount Rate':<46}{f'{totals[1]*100:.0f}%':>14}")
    print(f"{'Discount Amount':<46}{f'€{totals[2]:.2f}':>14}")
    print(f"{'Delivery Rate':<46}{f'€{totals[3]:.2f}':>14}")
    print("-" * 60)

"""
=======================================================================================================
===============================================  FR-06  ===============================================
=======================================================================================================
"""

def sales_history(sales):
    """
    Main function for FR-06. Menu for viewing past orders: show all of them,
    look one up by order ID, or 0 to go back. Only confirmed orders are in
    sales.csv, so cancelled ones never show up here.

    Args:
        sales (list): rows from load_sales()

    Returns:
    """

    # Create an infinite loop, return only through menu option 0
    while True:
        ## Graphically Display Menu
        print("\n")
        print("1. Display all completed orders")
        print("2. View an order using an order ID")
        print("0. Exit sales history")
        
        ## Collect Menu Choice, valid integer between 0 and 2
        menu_choice = get_valid_int("Select a menu option", 0, 2)
        
        ## Clear Screen
        clearscreen()
        
        ## Menu Selection matching 
        match menu_choice:
            case 0:
                print("exiting Sales History")
                return
            case 1:
                print("loading 'Display all completed orders'\n")
                display_all_orders(sales)
            case 2:
                print("loading 'View an order using an order ID'\n")
                display_order_by_id(sales, get_non_empty_string("Enter an Order ID").upper())

def display_all_orders(sales):
    """
    Lists every completed order once, with the customer and final amount.
    sales.csv has one row per product, so it skips order IDs it has
    already printed. Prints a message if there are no orders yet.

    Args:
        sales (list): rows from load_sales()

    Returns:
    """

    if not sales:
        print("No completed orders yet.")
        return
    unique_oids = set()
    for row in sales:
        if row["order_id"] not in unique_oids:
            unique_oids.add(row["order_id"])
            print(f"{row['order_id']:<6}{row['customer']:<20}€{row['final_amount']:.2f}") 
    return

def display_order_by_id(sales,order_id):
    """
    Prints the details of one order: customer, each product with its quantity,
    unit price and line total, then the subtotal, discount, delivery and final
    amount. The order totals are the same on every row, so they're taken from
    the first one. Prints a message if the order ID doesn't exist.

    Args:
        sales (list): rows from load_sales()
        order_id (str): order to show, e.g. "O001"

    Returns:
    """

    ## Collect all rows for a specific order id
    order_rows = []
    for row in sales:
        if row["order_id"] == order_id:
            order_rows.append(row)
    
    ## Check if order exists        
    if not order_rows:
        print(f"Order {order_id} does not exist.")
        return
    
    ## Collect totals from the first row
    first = order_rows[0]
    individual_order_totals = (first["subtotal"], first["discount_rate"], first["discount_amount"],
                            first["delivery_charge"], first["final_amount"])
    
    ## Print Order Header
    print("=" * 60)
    print(f"{' ' + order_id + ' ':=^60}\n")
    print(f"Customer: {first['customer']}\n")  
      
    ## Display individual items in an order
    for row in order_rows:
        item_summary = f"{row['product_id']} | {row['product_name']:<20}{row['quantity']:>4} x €{row['unit_price']:.2f}"
        line_total = row["line_total"]
        print(f"{item_summary:<46}{f'€{line_total:.2f}':>14}")

    ## Print Order Calculations
    print("-" * 60)
    print(f"{'TOTAL':<46}{f'€{individual_order_totals[4]:.2f}':>14}")
    print(f"{'PAYMENT STATUS':<46}{'PAID':>14}")
    print(f"{'Subtotal':<46}{f'€{individual_order_totals[0]:.2f}':>14}")
    print(f"{'Discount Rate':<46}{f'{individual_order_totals[1]*100:.0f}%':>14}")
    print(f"{'Discount Amount':<46}{f'€{individual_order_totals[2]:.2f}':>14}")
    print(f"{'Delivery Rate':<46}{f'€{individual_order_totals[3]:.2f}':>14}")
    print("-" * 60)
               
    return

"""
=======================================================================================================
===============================================  FR-07  ===============================================
=======================================================================================================
"""
# FR-07
## sales_reporting( products, sales )
## total_orders( sales )
## total_units_sold( sales )
## revenue_before_discounts( sales )
## total_discounts( sales )
## total_delivery_charges( sales )
## total_revenue_received( sales )
## most_purchased_product( sales )
## highest_revenue_product( sales )
## never_sold_products( products, sales )

def total_orders(sales):
    """returns the number of completed orders with unique order IDs"""
    return len({row["order_id"] for row in sales})

def total_units_sold(sales):
    """returns the total number of individual units sold"""
    return sum(row["quantity"] for row in sales)

def revenue_before_discounts(sales):
    """return the sum of line totals before discount and delivery"""
    return round(sum(row["line_total"] for row in sales), 2)

def one_row_of_each_order(sales):
    seen_orders = set()
    one_row_per_order = []
    for row in sales:
        if row["order_id"] not in seen_orders:
            seen_orders.add(row["order_id"])
            one_row_per_order.append(row)
    return one_row_per_order

def total_discounts(sales):
    """return the total discounts given"""
    return round(sum(row["discount_amount"] for row in one_row_of_each_order(sales)), 2)

def total_delivery_charges(sales):
    """returns the total delivery charges"""
    return round(sum(row["delivery_charge"] for row in one_row_of_each_order(sales)), 2)

def total_revenue_received(sales):
    """Total revenue, counted once per order"""
    return round(sum(row["final_amount"] for row in one_row_of_each_order(sales)), 2)

def most_purchased_product(sales):
    """returns ID, name and units of the product with the most units sold or None"""
    units = {}
    names = {}
    for row in sales:
        units[row["product_id"]] = units.get(row["product_id"], 0) + row["quantity"]
        names[row["product_id"]] = row["product_name"]
    if not units:
        return None
    most = max(units, key=units.get)
    return most, names[most], units[most]

def highest_revenue_product(sales):
    """returns ID, name and units of the product with the highest revenue or None"""
    revenue = {}
    names = {}
    for row in sales:
        revenue[row["product_id"]] = revenue.get(row["product_id"], 0) + row["line_total"]
        names[row["product_id"]] = row["product_name"]
    if not revenue:
        return None
    most = max(revenue, key=revenue.get)
    return most, names[most], revenue[most]

def never_sold_products(products, sales):
    """returns a sorted list of product ids that never appear in sales"""
    sold_products = {row["product_id"] for row in sales}
    return [pid for pid in collect_all_pid(products) if pid not in sold_products]

def sales_reporting(products, sales):
    """Print the full sales report (FR-07)."""
    print("\n" + "=" * 60)
    print("Sales report")
    print("=" * 60)
    if not sales:
        print("No orders yet")
    print(f"Total completed orders       : {total_orders(sales)}")
    print(f"Total units sold             : {total_units_sold(sales)}")
    print(f"Revenue before discounts     : {revenue_before_discounts(sales):.2f}")
    print(f"Total discounts provided     : {total_discounts(sales):.2f}")
    print(f"Total delivery charges       : {total_delivery_charges(sales):.2f}")
    print(f"Total revenue received       : {total_revenue_received(sales):.2f}")
 
    top_units = most_purchased_product(sales)
    top_revenue = highest_revenue_product(sales)
    if top_units is not None:
        print(f"Most frequently purchased    : {top_units[1]} ({top_units[0]}), {top_units[2]} units")
    else:
        print("Most frequently purchased    : None")
    if top_revenue is not None:
        print(f"Highest sales revenue        : {top_revenue[1]} ({top_revenue[0]}), {top_revenue[2]:.2f}")
    else:
        print("Highest sales revenue        : None")
 
    unsold = never_sold_products(products, sales)
    print("\nProducts never sold:")
    if unsold:
        print_product_header()
        for pid in unsold:
            display_product_by_pid(products, pid)
    else:
        print("  None - every product has been sold at least once")

"""
=======================================================================================================
===============================================  FR-08  ===============================================
=======================================================================================================
"""
# FR-08
## category_management( categories, products )
## initialise_categories( products )
## display_categories( categories )
## add_category( categories, name )
## category_exists( categories, name )
## products_in_category( products, category )
## category_report( categories, products )

def initialise_categories(products):
    """Returns a set of the default categories and any other existing ones"""
    categories = {"Electronics", "Accessories", "Office Supplies", "Furniture"}
    categories.update(product["category"] for product in products.values())
    return categories

def display_categories(categories):
    """prints all categories"""
    print("=== Categories ===")
    for category in sorted(categories):
        print(f"\t{category}")

def category_exists(categories, name):
    """return True if the category exists"""
    return find_category(categories, name) is not None

def add_category(categories, name):
    """Add a new category that doesn't exist or isn't empty"""
    name = name.strip()
    if not name:
        print("Category can not be empty")
        return False
    if category_exists(categories, name):
        print("Category already exists")
        return False
    categories.add(name)
    print(f"Added {name} to categories")
    return True

def products_in_category(products, category):
    """print and return the IDs of all products in category"""
    stored = find_category(set(product["category"] for product in products.values()), category)
    pids = [pid for pid in collect_all_pid(products) if stored is not None and products[pid]["category"] == stored]
    if not pids:
        print("No products in this category")
        return pids
    print_product_header()
    for pid in pids:
        display_product_by_pid(products, pid)
    return pids

def category_report(categories, products):
    """print which categories contain products and which are empty"""
    used = {product["category"] for product in products.values()}
    with_products = sorted(category for category in categories if category in used)
    without_products = sorted(category for category in categories if category not in used)
    print("\n=== Categories that contain products ===")
    for category in with_products:
        count = sum(1 for product in products.values() if product["category"] == category)
        print(f"\t{category} ({count} product{'s' if count != 1 else ''})")
    if not with_products:
        print("None")
    print("\n=== Categories that contain no products ===")
    for category in without_products:
        print(f"\t{category}")
    if not without_products:
        print("None")

def category_management(categories, products):
    """Run the categories sub menu (FR-08)"""
    while True:

        print("\n=== Product Categories ===")
        print("1. Display all categories")
        print("2. Add a new category")
        print("3. Check whether a category exists")
        print("4. Display products in a category")
        print("5. Category report")
        print("0. Back to main menu")
        choice = input("Please select an option: ").strip()
        
        clearscreen()
        
        match choice:
            case "1":
                print("loading Display all categories")
                display_categories(categories)
            case "2":
                print("loading Add a new category")
                add_category(categories, input("New category name: "))
            case "3":
                print("loading Check whether a category exists")
                name = get_non_empty_string("Category name: ")
                if category_exists(categories, name):
                    print(f"Category '{find_category(categories, name)}' exists.")
                else:
                    print("Category not found")
            case "4":
                print("loading Display products in a category")
                name = get_non_empty_string("Category name: ")
                if category_exists(categories, name):
                    products_in_category(products, name)
                else:
                    print("Category not found")
            case "5":
                print("loading Category report")
                category_report(categories, products)
            case "0":
                return
            case _:
                print("Invalid option, please enter 0-5")

"""
=======================================================================================================
===============================================  FR-09  ===============================================
=======================================================================================================
"""

def initialise_files():
    """Create products.csv and sales.csv if they do not exist and doesn't touch files that already exist"""
    
    # This is is the list of default products
    products_default = {
        "P001": {"name": "Wireless Mouse", "category": "Electronics", "price": 19.99, "stock": 25, "reorder_level": 5},
        "P002": {"name": "USB Keyboard", "category": "Electronics", "price": 29.99, "stock": 12, "reorder_level": 3},
        "P003": {"name": "USB Hub", "category": "Accessories", "price": 14.99, "stock": 2, "reorder_level": 5},
        "P004": {"name": "Notebook", "category": "Office Supplies", "price": 3.50, "stock": 50, "reorder_level": 10},
        "P005": {"name": "Desk Lamp", "category": "Furniture", "price": 34.99, "stock": 8, "reorder_level": 5},
        "P006": {"name": "Laptop Stand", "category": "Accessories", "price": 49.99, "stock": 3, "reorder_level": 5},
        "P007": {"name": "Pen Set", "category": "Office Supplies", "price": 5.99, "stock": 35, "reorder_level": 10},
        "P008": {"name": "Headphones", "category": "Electronics", "price": 59.99, "stock": 15, "reorder_level": 4},
    }
    
    ## CSV column order for both files
    SALES_FIELDS = ["order_id", "customer", "product_id", "product_name", "quantity", "unit_price",
                    "line_total", "subtotal", "discount_rate", "discount_amount", "delivery_charge", "final_amount"]
    
    if not os.path.exists(PRODUCTS_FILE):
        save_products(products_default, PRODUCTS_FILE)
    # Also rewrite the header if sales.csv exists but is completely empty
    if not os.path.exists(SALES_FILE) or os.path.getsize(SALES_FILE) == 0:
        with open(SALES_FILE, "w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(SALES_FIELDS)

def load_products(csv_name):
    """Load products from a csv file into a dictionary keyed by product ID"""
    
    products={}
    if os.path.exists(csv_name):  
        with open(csv_name, newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                try:
                    products[row["product_id"].strip()] = {
                        "name": row["name"].strip(),
                        "category": row["category"].strip(),
                        "price": float(row["price"]),
                        "stock": int(row["stock"]),
                        "reorder_level": int(row["reorder_level"]),}
                except(KeyError, ValueError, AttributeError):
                    print("Skipped invalid row")
                    
    return products

def save_products(products, csv_name):
    """Write the whole products dictionary to a csv file"""
    
    # Fields for products.csv
    PRODUCT_FIELDS = ["product_id", "name", "category", "price", "stock", "reorder_level"]
    
    try:
        with open(csv_name, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(PRODUCT_FIELDS)
            for pid, product in products.items():
                writer.writerow([
                    pid, product["name"], product["category"],
                    f"{product['price']:.2f}", product["stock"],
                    product["reorder_level"],])
        return True
    except OSError as error:
        print(f"Error: could not save {csv_name} ({error})")
        return False

def load_sales(csv_name="sales.csv"):
    """
    Reads sales.csv and makes a dictionary for each row, skipping the header.
    main() calls this every time the menu comes up.

    Args:
        csv_name (str): path to sales.csv

    Returns:
        list: one dict per row, keys are the column names (values various types, depending on the variable, see function)
    """
    
    ## (1) Define sales list
    sales = []
    
    ## (2) Open CSV and create a dictionary for each row, then append to sales list
    with open(csv_name, "r", encoding="utf-8-sig") as sales_infile:
        # Iterate through rows in CSV, make a dictionary for each row and add to sales
        for row in sales_infile:
            row = row.strip() # Clean "\n" from row

            if row == "":
                continue

            if row == "order_id,customer,product_id,product_name,quantity,unit_price,line_total,subtotal,discount_rate,discount_amount,delivery_charge,final_amount":
                continue # Skip the header row
            
            else:
                row = row.split(",")    # Make each row into a list, so I can call each element through indexing
                row_dict = {}           # Initialise Row Dictionary

                # Skip rows with the wrong number of columns or values that aren't numbers
                if len(row) != 12:
                    print("Skipped invalid row in sales file")
                    continue
                try:
                    row_dict["order_id"]        = row[0]
                    row_dict["customer"]        = row[1]
                    row_dict["product_id"]      = row[2]
                    row_dict["product_name"]    = row[3]
                    row_dict["quantity"]        = int(row[4])
                    row_dict["unit_price"]      = float(row[5])
                    row_dict["line_total"]      = float(row[6])
                    row_dict["subtotal"]        = float(row[7])
                    row_dict["discount_rate"]   = float(row[8])
                    row_dict["discount_amount"] = float(row[9])
                    row_dict["delivery_charge"] = float(row[10])
                    row_dict["final_amount"]    = float(row[11])
                except ValueError:
                    print("Skipped invalid row in sales file")
                    continue

                sales.append(row_dict)
    
    ## (3) Return sales list       
    return sales

def append_sale(order_id, customer, shopping_basket, totals, csv_name="sales.csv"):
    """
    Adds one row to sales.csv for each product in the order, all with the same
    order ID. The order totals go on every row. Only ever appends, so old sales
    don't get overwritten (BR-14). Only called from FR-05 once an order is confirmed.

    Args:
        order_id (str): from generate_order_id()
        customer (str): customer name
        shopping_basket (list): (pid, name, quantity, unit_price) tuples
        totals (tuple): totals from FR-04
        csv_name (str): path to sales.csv

    Returns:
    """
    
    ## (1) Define order_rows list
    order_rows = []
    
    ## (2) Construct row from inputs
    for item in shopping_basket:
        line_total = item[2] * item[3]
        row = (f"{order_id},{customer},{item[0]},{item[1]},{item[2]},{item[3]:.2f},{line_total:.2f},"
               f"{totals[0]:.2f},{totals[1]},{totals[2]:.2f},{totals[3]:.2f},{totals[4]:.2f}")
        order_rows.append(row)
    
    ## (3) Check if empty CSV is ready to write?
    with open(csv_name, "r", encoding="utf-8-sig") as sales_infile:
        for row in sales_infile:
            new_line = ("\n" in row) # Returns True if ready to write, False if not
            
            # If not ready to write
            if not new_line:
                with open(csv_name, "a", encoding="utf-8") as sales_outfile:
                        sales_outfile.write("\n") # Add a '\n' to the end of the row missing a \n
    
    ## (4) Write sales rows to CSV
    with open(csv_name, "a", encoding="utf-8") as sales_outfile:
        for row in order_rows:
            sales_outfile.write(f"{row}\n")

"""
=======================================================================================================
===============================================  FR-10  ===============================================
=======================================================================================================
"""

def main(categories):
    """
    Loads products and sales, shows the menu and runs whatever was picked.
    The while loop at the bottom calls this again after each option, so the
    data gets reloaded every time. categories is made once at the bottom and
    passed in, so categories added in FR-08 aren't lost between menus.

    Args:
        categories (set): category set shared between every call of main()

    Returns:
    """

    clearscreen()
    
    ## Check if sales.csv and products.csv exists. If not, make them
    initialise_files()
    
    ## Load products and sales from the CSV file
    products = load_products(PRODUCTS_FILE)
    sales = load_sales(SALES_FILE)
    categories.update(initialise_categories(products))

    ## Graphically Display Menu
    display_menu()
    
    ## Collect Menu Choice, valid integer between 1 and 6
    menu_choice = get_valid_int("Select a menu option", 0, 6)
    
    ## Clear Screen
    clearscreen()
    
    ## Menu Selection matching 
    match menu_choice:
        case 1:
            print("loading Product Inventory Management\n")
            product_inventory_management(products, categories)
        case 2:
            print("loading Inventory Reports\n")
            inventory_reporting(products)
            input("\nPress ENTER to return to the main menu...")
        case 3:
            print("loading Customer Order Management\n")
            customer_order_management(products)
            input("\nPress ENTER to return to the main menu...")
        case 4:
            print("loading Sales History\n")
            sales_history(sales)
        case 5:
            print("loading Sales Reports\n")
            sales_reporting(products,sales)
            input("\nPress ENTER to return to the main menu...")
        case 6:
            print("loading Product Category Management")
            category_management(categories,products)
        case 0:
            print("Exiting program...")
            sys.exit(0)

def display_menu():
    """
    Prints the logo and the menu.

    Args:

    Returns:
    """

    print(r"    ▄▄▄▄    ▄▄▄▄▄▄      ▄▄▄▄     ▄▄▄▄▄▄   ▄▄▄  ▄▄▄    ▄▄▄▄  ")
    print(r" ▄█▀▀▀▀█   ██▀▀▀▀██   ██▀▀██    ▀▀██▀▀   ███  ███  ▄█▀▀▀▀█  ")
    print(r" ██▄       ██    ██  ██    ██     ██     ████████  ██▄      ")
    print(r"  ▀████▄   ███████   ██    ██     ██     ██ ██ ██   ▀████▄  ")
    print(r"      ▀██  ██    ██  ██    ██     ██     ██ ▀▀ ██       ▀██ ")
    print(r" █▄▄▄▄▄█▀  ██▄▄▄▄██   ██▄▄██    ▄▄██▄▄   ██    ██  █▄▄▄▄▄█▀ ")
    print(r"  ▀▀▀▀▀    ▀▀▀▀▀▀▀     ▀▀▀▀     ▀▀▀▀▀▀   ▀▀    ▀▀   ▀▀▀▀▀   ")  
    print( "")
    print( "==========================  MENU  ==========================")
    print( "")
    print( "1. Product Inventory Management")
    print( "2. Inventory Reports")
    print( "3. Customer Order Management")
    print( "4. Sales History")
    print( "5. Sales Reports")
    print( "6. Product Category Management")
    print( "0. Exit Program")

def get_valid_int(prompt, min_value, max_value):
    """
    Keeps asking until the user types a whole number between min_value and max_value.

    Args:
        prompt (str): what to show the user
        min_value (int): lowest allowed
        max_value (int): highest allowed

    Returns:
        int: the number they entered
    """

    # Define valid_value, used to track if value is valid or not in while loop
    valid_value = False
    
    ## While value not valid, ask for a value, then make sure its numeric and not empty,
    ## then try to cast as an integer before comparing against min and max constraints.
    while not valid_value:
        print(prompt, end=" ") # Print Prompt Message
        valid_int = input(">>> ")
        if valid_int != "" and valid_int.isnumeric():
            try:
                valid_int = int(valid_int)
            except ValueError:
                print("Please enter a whole number")
                continue
        else:
            print("Please enter a whole number")
            continue

        if valid_int >= min_value and (max_value is None or valid_int <= max_value):
            valid_value = True
        elif max_value is None:
            print(f"Please enter a number of at least {min_value}")
        else:
            print(f"Please enter a number between {min_value} and {max_value}")
        
    return valid_int

def get_valid_float(prompt, min_value, max_value=None):
    """
    Same as get_valid_int() but for floats.

    Args:
        prompt (str): what to show the user
        min_value (float): lowest allowed
        max_value (float): highest allowed, None means no max

    Returns:
        float: the number they entered
    """

    # Define valid_value, used to track if value is valid or not in while loop
    valid_value = False
    
    ## While value not valid, ask for a value, then make sure its numeric and not empty,
    ## then try to cast as a float before comparing against min and max constraints.
    while not valid_value:
        print(prompt, end=" ") # Print Prompt Message
        valid_float = input(">>> ")
        try:
            valid_float = float(valid_float)
        except ValueError:
            print("Please enter a number")
            continue

        # float() also accepts "inf" and "nan", which aren't real prices
        if not math.isfinite(valid_float):
            print("Please enter a number")
            continue

        if valid_float >= min_value and (max_value is None or valid_float <= max_value):
            valid_value = True
        elif max_value is None:
            print(f"Please enter a number of at least {min_value}")
        else:
            print(f"Please enter a number between {min_value} and {max_value}")

    return valid_float

def get_valid_confirmation(prompt):
    """
    Asks a yes/no question until the user types y or n.

    Args:
        prompt (str): the question

    Returns:
        bool: True for y, False for n
    """

    while True:
        print(prompt, end=" (Y/N) ")
        answer = input(">>> ")

        if answer.lower() == "y":
            return True
        elif answer.lower() == "n":
            return False

def get_non_empty_string(prompt):
    """
    Keeps asking until the user types something that isn't blank.

    Args:
        prompt (str): what to show the user

    Returns:
        str: what they typed
    """
    
    # Define non_empty_string
    non_empty_string = ""
    
    # Loop runs as long as non_empty_string is an empty string
    while non_empty_string == "":
        print(prompt, end=" ") # Print Prompt Message
        non_empty_string = input(">>> ").strip() # Spaces on their own count as empty
    
    return non_empty_string

"""
=======================================================================================================
===============================================  Extras  ==============================================
=======================================================================================================
"""

def clearscreen():
    """
    Clears the terminal (cls on Windows, clear on Mac/Linux).

    Args:

    Returns:
    """

    os.system('cls' if os.name == 'nt' else 'clear')

""" 
==========================================================================================================
    Main Program
========================================================================================================== """

## Working directory: always the folder this file is in, so the CSVs are found
## no matter where the program is run from
os.chdir(os.path.dirname(os.path.abspath(__file__)))

## File Locations
PRODUCTS_FILE = "products.csv"
SALES_FILE = "sales.csv"

categories = set()

# Program will just immediately call main()
while True:
    main(categories)