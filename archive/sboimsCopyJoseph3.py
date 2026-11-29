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

import os # Clear-screen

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
    while True:
        pid = get_non_empty_string("Please enter a unique product ID: ").upper()
        if pid in products:
            print("Product ID already exists")
        else:
            break
    name = get_non_empty_string("Please enter a product name: ")
    while True:
        category_input = get_non_empty_string("Please enter a non empty category: ")
        category= find_category(categories, category_input)
        if category is not None:
            break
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
            new_value = round(get_valid_int("New price: ", 0, None), 2)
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
            total_value += product["stock"] * products["stock"]
    return total_value

def average_product_value(products):
    """Return the average unit price"""
    total_value = 0
    unique_products = 0
    for product in product.values():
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
    print("\n"+"="*50)
    print("Inventory report")
    print("="*50)
    if not products:
        print("No products in inventory")
        return
    print(f"Total number of products : {total_products(products)}")
    print(f"Total units in stock     : {total_units_stocked(products)}")
    print(f"Total inventory value    : {total_inventory_value(products)}")
    print(f"Average product price    : {average_product_value(products)}")
    print("\nMost expensive product:")
    print_product_header()
    most_expensive_product(products)
    print("\nCheapest product:")
    print_product_header()
    most_cheap_product(products)
    print("\nProducts requiring replenishment:")
    reorder_warn(products)

"""
=======================================================================================================
===============================================  FR-03  ===============================================
=======================================================================================================
"""

#def customer_order_management(products):

## TODO need FR-09 (products files): load_products, save_products, initialise_files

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
    return len({row["quantity"] for row in sales})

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
    most = max(revenue, key=units.get)
    return most, names[most], revenue[most]

def never_sold_products(products, sales):
    """returns a sorted list of product ids that never appear in sales"""
    sold_products = {row["product_id"] for row in sales}
    return [pid for pid in collect_all_pid(products) if pid not in sold_products]

def sales_reporting(products, sales):
    """Print the full sales report (FR-07)."""
    print("\n" + "=" * 50)
    print("Sales report")
    print("=" * 50)
    if not sales:
        print("No orders yet")
    print(f"Total completed orders       : {total_orders(sales)}")
    print(f"Total units sold             : {total_units_sold(sales)}")
    print(f"Revenue before discounts     : {revenue_before_discounts(sales)}")
    print(f"Total discounts provided     : {total_discounts(sales)}")
    print(f"Total delivery charges       : {total_delivery_charges(sales)}")
    print(f"Total revenue received       : {total_revenue_received(sales)}")
 
    top_units = most_purchased_product(sales)
    top_revenue = highest_revenue_product(sales)
    if top_units is not None:
        print(f"Most frequently purchased    : {top_units[1]} ({top_units[0]}), {top_units[2]} units")
    else:
        print("Most frequently purchased    : None")
    if top_revenue is not None:
        print(f"Highest sales revenue        : {top_revenue[1]} ({top_revenue[0]}), {top_revenue[2]}")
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
## TODO after I slumber

"""
=======================================================================================================
===============================================  FR-09  ===============================================
=======================================================================================================
"""

def initialise_files():
    """Create products.csv and sales.csv if they do not exist and doesn't touch files that already exist"""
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

## File Locations
PRODUCTS_FILE = "products.csv"
SALES_FILE = "sales.csv"

## CSV column order
PRODUCT_FIELDS = ["product_id", "name", "category", "price", "stock", "reorder_level"]
SALES_FIELDS = ["order_id", "customer", "product_id", "product_name", "quantity", "unit_price",
                "line_total", "subtotal", "discount_rate", "discount_amount", "delivery_charge", "final_amount"]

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