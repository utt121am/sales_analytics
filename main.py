import json


print("\t\t========== SALES & INVENTORY SYSTEM ==========")
print("""PRODUCTS
1. Display products
2. Add product
3. Update product
4. Delete product
5. Search product
6. Filter by category
7. Low-stock report

SALES
8. Record a sale
9. Sales history
10. Find sales by product
11. Cancel a sale

ANALYTICS
12. Total revenue
13. Best-selling product
14. Revenue by category
15. Top 3 products by revenue
16. Inventory valuation
17. Sales summary

0. Exit
""")

choice = int(input("Enter choice: "))
match(choice):
    
    case(0):
        print("You Enter 0 to Quit. Thank You !")

    case(1):
        print("You Enter 1 to Display products")
<<<<<<< HEAD
        try:
            with open("data/products.json","r") as file:
                products = json.load(file)
                for i,product in enumerate(products):
                    print(f"\t------------{i+1} item details----------")
                    for k,v in product.items():
                        print(f"{i} - {k}: {v}")
                    print("\t==========================")
        except Exception:
            print("an internal configuration Error! check is the file exist or empty.")
        
        finally:
            print("Complete the Task.")

=======
>>>>>>> ec86999b46c27c02eeb79e7ba5b583530bfe2330
    
    case(2):
        
        print("You Enter 2 to Add product")
        products = []
        product = {}
        product_id = input("Enter Product id: ")
        product_name = input("Enter Product name: ")
        product_category = input("Enter Product category: ")
        product_price = input("Enter Product price: ")
        product_stock = input("Enter Product stock: ")
        
        product['product_id'] = product_id
        product['product_name'] = product_name
        product['product_category'] = product_category
        product['product_price'] = product_price
        product['product_stock'] = product_stock
        print(product)
<<<<<<< HEAD
        try:
            with open("data/products.json","r") as read_file:
                products = json.load(read_file)   
        except Exception:
            products = []
        products.append(product)
        
        try:
            with open("data/products.json","w") as write_file:
                json.dump(products, write_file, indent=4)
        except Exception:
            print("An internal Error occure.")

    case(3):
        print("You Enter 1")
    
    case(4):
        print("You Enter 4 to Delete product")
        id = input("Enter the id of the product to delete: ")
        try:
            with open("data/products.json","r") as read_file:
                products = json.load(read_file)   
        except Exception:
            products = []
        new_products = []
        if products: new_products = list(filter(lambda product: product.get('product_id') != id, products))
        print('new_products: ', new_products)
        try:
            with open("data/products.json","w") as write_file:
                json.dump(new_products, write_file, indent=4)
        except Exception:
            print("An internal Error occure.")
=======
        products.append(product)
        
        with open("data/products.json","w") as file:
            json.dump(products, file, indent=4)

    case(1):
        print("You Enter 1")
    
    case(1):
        print("You Enter 1")
>>>>>>> ec86999b46c27c02eeb79e7ba5b583530bfe2330

    case(1):
        print("You Enter 1")
    
    case(1):
        print("You Enter 1")

    case(1):
        print("You Enter 1")
    
    case(1):
        print("You Enter 1")

    case(1):
        print("You Enter 1")
    
    case(1):
        print("You Enter 1")

    case(1):
        print("You Enter 1")
    
    case(1):
        print("You Enter 1")

    case(1):
        print("You Enter 1")
        
    case _:
        print('You Enter invalid Entry')
