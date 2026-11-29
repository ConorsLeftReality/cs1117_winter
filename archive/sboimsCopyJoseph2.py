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

""" 
==========================================================================================================
    Functions
========================================================================================================== 

# FR-01
## product_inventory_management( products, categories )
## collect_all_pid( products )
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
    print(f"{'ID':<6}{'Name':<14}{'Category':<18}{'Price':<9}{'Stock':<9}Reorder level")
    print("="*75)    


def display_product_by_pid(products, inputted_pid):
    """Print one product in one line
    Returns:
        True if the product was found, otherwise False
    """
    product = products.get(inputted_pid)
    if product is None:
        print("Product not found")
        return False
    print(f"{inputted_pid:<6}{product['name']:<14}{product['category']:<18}{(product['price']):>9}{product['stock']:<9}{product['reorder_level']}")

    return True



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
===============================================  FR-03  ===============================================
=======================================================================================================
"""

#def customer_order_management(products):

## TODO need FR-09 (products files): load_products, save_products, initialise_files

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
    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", newline="") as file:
            csv.writer(file).writerow(SALES_FIELDS)

def load_products(csv_name):
    """Load products from a csv file into a dictionary keyed by product ID"""
    
    products={}
    if not os.path.exists(csv_name):
        return products
    with open(csv_name, newline="") as file:
        for row in csv.DictReader(file):
            try:
                products[row]["product_id"].strip()] = {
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
        with open(csv_name, "w", newline="") as file:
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
    Inputs:     csv_name (string, links to the csv storing sale data)
    Outputs:    sales (list)
    
    This function makes a dictionary for each row in the CSV, then adds that dictionary to a sales list
    The sales list is returned
    
    THIS IS CALLED IN FR-05 ON CONFIRMATION ONLY, RELOAD OF SALES AND PRODUCTS IS DONE IN main()
    """
    
    ## (1) Define sales list
    sales = []
    
    ## (2) Open CSV and create a dictionary for each row, then append to sales list
    with open(csv_name, "r") as sales_infile:
        # Iterate through rows in CSV, make a dictionary for each row and add to sales
        for row in sales_infile: 
            row = row.strip() # Clean "\n" from row
            
            if row == "order_id,customer,product_id,product_name,quantity,unit_price,line_total,subtotal,discount_rate,discount_amount,delivery_charge,final_amount":
                continue # Skip the header row
            
            else:
                row = row.split(",")    # Make each row into a list, so I can call each element through indexing
                row_dict = {}           # Initialise Row Dictionary
                
                row_dict["order_id"]        = row[0]
                row_dict["customer"]        = row[1]
                row_dict["product_id"]      = row[2]
                row_dict["product_name"]    = row[3]
                row_dict["quantity"]        = row[4]
                row_dict["unit_price"]      = row[5]
                row_dict["line_total"]      = row[6]
                row_dict["subtotal"]        = row[7]
                row_dict["discount_rate"]   = row[8]
                row_dict["discount_amount"] = row[9]
                row_dict["delivery_charge"] = row[10]
                row_dict["final_amount"]    = row[11]
            
                sales.append(row_dict)
    
    ## (3) Return sales list       
    return sales

def append_sale(order_id, customer, shopping_basket, totals, csv_name="sales.csv"):
    """
        Inputs:     order_id (string)
                    customer (string)
                    shopping_basket (list containing tuples, see data structures in INFORMATION)
                    totals (tuple, see data structures in INFORMATION)
                    csv_name (string, links to the csv storing sale data)
        Outputs:    None
        
        This function adds a row with the same order_id for each product in an order. 
        Product ID, Product name, Quantity ordered and Unit price are found from the tuples 
        in the shopping_basket list. 
        
        THIS IS CALLED IN FR-05 ON CONFIRMATION ONLY, RELOAD OF SALES AND PRODUCTS IS DONE IN main()
    """
    
    ## (1) Define order_rows list
    order_rows = []
    
    ## (2) Construct row from inputs
    for item in shopping_basket:
        row = (f"{order_id},{customer},{item[0]},{item[1]},{item[2]},{item[3]},{(int(item[2]) * float(item[3]))},{totals[0]},{totals[1]},{totals[2]},{totals[3]},{totals[4]}")
        order_rows.append(row)
    
    ## (3) Check if empty CSV is ready to write?
    with open(csv_name, "r") as sales_infile:
        for row in sales_infile:
            new_line = ("\n" in row) # Returns True if ready to write, False if not
            
            # If not ready to write
            if not new_line:
                with open(csv_name, "a") as sales_outfile:
                        sales_outfile.write("\n") # Add a '\n' to the end of the row missing a \n
    
    ## (4) Write sales rows to CSV
    with open(csv_name, "a") as sales_outfile:
        for row in order_rows:
            sales_outfile.write(f"{row}\n")
        
    return None

"""
=======================================================================================================
===============================================  FR-10  ===============================================
=======================================================================================================
"""

def main():
    
    display_menu()
    
    menu_choice = get_valid_int("Select a menu option", 1, 6)
    
    ## Menu Selection 
    match menu_choice:
        case 1:
            print("loading 1")
            #product_inventory_management(products,categories)
        case 2:
            print("loading 2")
            #inventory_reporting(products)
        case 3:
            print("loading 3")
            #customer_order_management(products)
        case 4:
            print("loading 4")
            #sales_history(sales)
        case 5:
            print("loading 5")
            #sales_reporting(products,sales)
        case 6:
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
===============================================  Extras  ==============================================
=======================================================================================================
"""

def clearscreen():
    
    os.system('cls' if os.name == 'nt' else 'clear')
        
    return

""" 
==========================================================================================================
    Main Program
========================================================================================================== """

## File Locations
PRODUCTS_FILE = "products.csv"
SALES_FILE = "sales.csv"

# Program will just immediately call main()
main()