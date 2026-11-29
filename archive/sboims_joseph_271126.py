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
"""

## File Locations
PRODUCTS_FILE = "products.csv"
SALES_FILE = "sales.csv"

## CSV column order
PRODUCT_FIELDS = ["product_id", "name", "category", "price", "stock", "reorder_level"]
SALES_FIELDS = ["order_id", "customer", "product_id", "product_name", "quantity", "unit_price",
                "line_total", "subtotal", "discount_rate", "discount_amount", "delivery_charge", "final_amount"]

# products: This is the dictionary returned by load_products()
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
==========================================================================================================
    Module Imports
========================================================================================================== """

import os # Clear-screen

""" 
==========================================================================================================
    Functions
========================================================================================================== 

# FR-01 -
## product_inventory_management( products, categories )
## collect_all_pid( products )
## add_product( products, categories )
## modify_product( products )
## display_product_by_pid( products, inputted_pid )
## reorder_warn( products )

# FR-02 -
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
## select_item( available_products, list_start, recursion_counter=0 )
## select_item_by_pid( available_products )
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
## update_inventory( products, shopping_basket )
## display_receipt( order_id, customer, shopping_basket, totals )

# FR-06
## sales_history( sales )
## display_all_orders( sales )
## display_order_by_id( sales, order_id )

# FR-07 -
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

# FR-08 -
## category_management( categories, products )
## initialise_categories( products )
## display_categories( categories )
## add_category( categories, name )
## category_exists( categories, name )
## products_in_category( products, category )
## category_report( categories, products )

# FR-09 -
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
## get_non_empty_string( prompt )

# Additional Functions
## clearscreen()

==========================================================================================================
"""

 
## Write Functions here, divide each FR with the divider below (between this and main()) 

"""
=======================================================================================================
===============================================  FR-01  ===============================================
=======================================================================================================
"""
# FR-01 -
## product_inventory_management( products, categories )
## collect_all_pid( products )
## add_product( products, categories )
## modify_product( products )
## display_product_by_pid( products, inputted_pid )
## reorder_warn( products )

def collect_all_pid(products):
    """Returns sorted list of every products ID"""
    return sorted(products.keys())

def print_product_header():
    """print the column headings used when listing products"""
    print(f"")

def product_inventory_management(products, categories):
    """ The product inventory sub menu (FR-01)"""
    while True:
        print("/n=== Product Inventory ===")
        print("1. Display all products")
        print("2. Search for a product")
        print("3. Add a new product")
        print("4. Update price or stock")
        print("5. Show products below reorder level")
        print("0. Back to main menu")
        choice = input("Please select an option: ").strip()
        match choice:
            case "1":
                display


"""
=======================================================================================================
===============================================  FR-10  ===============================================
=======================================================================================================
"""

def main():
    
    display_menu()
    
    menu_choice = get_valid_int("Select a menu option", 1, 6)
    
    ## Menu Selection 
    
    if menu_choice == 1:
        print("loading 1")
        #product_inventory_management(products,categories)
    elif menu_choice == 2:
        print("loading 2")
        #inventory_reporting(products)
    elif menu_choice == 3:
        print("loading 3")
        #customer_order_management(products)
    elif menu_choice == 4:
        print("loading 4")
        #sales_history(sales)
    elif menu_choice == 5:
        print("loading 5")
        #sales_reporting(products,sales)
    elif menu_choice == 6:
        print("loading 6")
        #category_management(categories,products)
    
    return

def display_menu():
    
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

def get_valid_int(prompt, min_value, max_value):
    """
    Inputs:     prompt (string)
                min_value (int)
                max_value (int)
    Outputs:    valid_float (int)
    
    Displays an inputted prompt message (str), takes a user input and returns, 
    if within the mininum and maximum constraints, a valid int.
    """
    
    # Print Prompt Message
    print(prompt)
    
    # Define valid_int
    valid_int = ""
    
    # Define valid_value, used to track if value is valid or not in while loop
    valid_value = False
    
    ## While value not valid, ask for a value, then make sure its numeric and not empty,
    ## then try to cast as an integer before comparing against min and max constraints.
    while not valid_value:
        valid_int = input(">>> ")
        if valid_int != "" and valid_int.isnumeric():
            try:
                valid_int = int(valid_int)
            except ValueError:
                continue
        else:
            continue
        
        if ((valid_int >= min_value) and (valid_int <= max_value)):
            valid_value = True
        
    return valid_int

def get_valid_float(prompt, min_value, max_value=None):
    """
    Inputs:     prompt (string)
                min_value (float)
                max_value (float)
    Outputs:    valid_float (float)
    
    Displays an inputted prompt message (str), takes a user input and returns, 
    if within the mininum and maximum constraints, a valid float.
    """

    # Print Prompt Message
    print(prompt)
    
    # Define valid_float
    valid_float = ""
    
    # Define valid_value, used to track if value is valid or not in while loop
    valid_value = False
    
    ## While value not valid, ask for a value, then make sure its numeric and not empty,
    ## then try to cast as a float before comparing against min and max constraints.
    while not valid_value:
        valid_float = input(">>> ")
        if valid_float != "" and valid_float.isnumeric():
            try:
                valid_float = float(valid_float)
            except ValueError:
                continue
        else:
            continue
        
        if ((valid_float >= min_value) and (valid_float <= max_value)):
            valid_value = True
    
    valid_float = float(valid_float)
    return valid_float

def get_non_empty_string(prompt):
    """
    Inputs:     prompt (string)
    Outputs:    non_empty_string (string)
    
    Displays an inputted prompt message (str), takes a user input and returns 
    if user input not an empty string.
    """
    
    # Print Prompt Message
    print(prompt)
    
    # Define non_empty_string
    non_empty_string = ""
    
    # Loop runs as long as non_empty_string is an empty string
    while non_empty_string == "":
        non_empty_string = input(">>> ")
    
    return non_empty_string

"""
=======================================================================================================
==========================================  Extra Functions  ==========================================
=======================================================================================================
"""

def clearscreen():
    
    os.system('cls' if os.name == 'nt' else 'clear')
        
    return

""" 
==========================================================================================================
    Main Program
========================================================================================================== """

# Program will just immediately call main()
main()