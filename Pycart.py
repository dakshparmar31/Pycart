import numpy as np
import matplotlib.pyplot as plt

class Person:
    def __init__(self, name):
        self.name = name

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.cart = ShoppingCart()

    def generate_bill(self):
        print(f"\n{'-'*40}")
        print(f"Bill for {self.name}:")
        print(f"{'_'*40}")
        print(f"{'Product Name':<25} {'Price':<10} {'GST (18%)':<15} {'Total Price':<15}")
        print(f"{'_'*40}")
        
        prices = np.array([product.price for product in self.cart.products])
        gst = prices * 0.18  # 18% GST using NumPy
        total_prices = prices + gst
        total = np.sum(total_prices)

        for i, product in enumerate(self.cart.products):
            # Convert NumPy scalars to Python floats for proper formatting
            price = float(prices[i])
            gst_amount = float(gst[i])
            total_price = float(total_prices[i])
            print(f"{product.name:<25} {price:<10.2f} {gst_amount:<15.2f} {total_price:<15.2f}")
        
        print(f"{'_'*40}")
        print(f"{'Total:':<50} {float(total):<10.2f}")
        print(f"{'_'*40}")
        print("Thank you for shopping!\n")
        
        
        # Save bill to file
        self.save_bill_to_file(total, total_prices, gst, prices)

    def save_bill_to_file(self, total, total_prices, gst, prices):
      with open(f"bill_{self.name}_{len(self.cart.products)}.txt", "w") as f:
        f.write(f"{'-'*40}\n")
        f.write(f"Bill for {self.name}:\n")
        f.write(f"{'_'*40}\n")
        f.write(f"{'Product Name':<25} {'Price':<10} {'GST (18%)':<15} {'Total Price':<15}\n")
        f.write(f"{'_'*40}\n")
        for i, product in enumerate(self.cart.products):
            price = float(prices[i])
            gst_amount = float(gst[i])
            total_price = float(total_prices[i])
            f.write(f"{product.name:<25} {price:<10.2f} {gst_amount:<15.2f} {total_price:<15.2f}\n")
        f.write(f"{'_'*40}\n")
        f.write(f"{'Total:':<50} {float(total):<10.2f}\n")
        f.write(f"{'_'*40}\n")
        f.write("Thank you for shopping!\n")
class Staff(Person):
    def __init__(self, staff_id, password):
        super().__init__(name=None)
        self.staff_id = staff_id
        self.password = password

    def verify_credentials(self, staff_id, password):
        return self.staff_id == staff_id and self.password == password

    def add_product(self, category, product):
        category.add_product(product)

    def view_income(self, monthly_sales):
        sales = np.array(monthly_sales)
        total_income = np.sum(sales)
        avg_income = np.mean(sales)
        print(f"Total Income: {total_income}")
        print(f"Average Income: {avg_income}")

    def view_user_data(self, user):
        if user:
            print(f"\nUser {user.name}'s Shopping Cart:")
            if not user.cart.products:
                print("  Cart is empty.")
            else:
                print(f"{'-'*40}")
                print(f"{'Product Name':<25} {'Price':<10}")
                print(f"{'-'*40}")
                for product in user.cart.products:
                    print(f"{product.name:<25} {product.price:<10}")
                print(f"{'-'*40}")
        else:
            print("User not found.")

    def view_stock_graph(self, categories):
        category_names = list(categories.keys())
        stock_counts = [len(categories[cat].products) for cat in category_names]
        
        plt.figure(figsize=(10, 6))
        plt.bar(category_names, stock_counts)
        plt.title('Product Stock by Category')
        plt.xlabel('Categories')
        plt.ylabel('Number of Products')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} (Price: {self.price})"

class ProductCategory:
    def __init__(self, category_name):
        self.category_name = category_name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        print(f"{self.category_name} Products:")
        if not self.products:
            print("  No products available.")
        for product in self.products:
            print(f"- {product.name} | Price: {product.price}")

class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_to_cart(self, product):
        self.products.append(product)

    def calculate_total(self):
        prices = np.array([product.price for product in self.products])
        return np.sum(prices)

class ShoppingSystem:
    def __init__(self):
        self.categories = {
            "Electric": ProductCategory("Electric"),
            "Fashion": ProductCategory("Fashion"),
            "Grocery": ProductCategory("Grocery"),
            "Footwear": ProductCategory("Footwear")
        }
        self.users = {}

        # Adding sample products
        self.categories["Electric"].add_product(Product("Phone", 70000))
        self.categories["Electric"].add_product(Product("Laptop", 120000))
        self.categories["Electric"].add_product(Product("Headphones", 1500))
        self.categories["Electric"].add_product(Product("TV", 85000))

        self.categories["Fashion"].add_product(Product("T-shirt", 250))
        self.categories["Fashion"].add_product(Product("Jeans", 500))
        self.categories["Fashion"].add_product(Product("Jacket", 800))

        self.categories["Grocery"].add_product(Product("Milk", 35))
        self.categories["Grocery"].add_product(Product("Eggs", 10))
        self.categories["Grocery"].add_product(Product("Bread", 25))

        self.categories["Footwear"].add_product(Product("Sneakers", 6000))
        self.categories["Footwear"].add_product(Product("Boots", 300))
        self.categories["Footwear"].add_product(Product("Flip Flops", 100))

    def display_categories(self):
        print("Please choose a category:")
        for idx, category in enumerate(self.categories, 1):
            print(f"{idx}. {category}")
        print("5. Exit")

    def handle_user(self):
        name = input("Enter your name: ")
        if name in self.users:
            user = self.users[name]
            print(f"Welcome back, {name}!")
        else:
            user = User(name)
            self.users[name] = user
            print(f"New user created: {name}")
        
        while True:
            self.display_categories()
            choice = input("Enter number corresponding to your choice: ")

            actions = {
                '1': lambda: self.handle_category(user, "Electric"),
                '2': lambda: self.handle_category(user, "Fashion"),
                '3': lambda: self.handle_category(user, "Grocery"),
                '4': lambda: self.handle_category(user, "Footwear"),
                '5': lambda: "exit"
            }

            action = actions.get(choice)
            if action:
                if action == "exit":
                    break
                action()
            else:
                print("Invalid choice, please try again.")
            
            return_choice = input("Return? (yes/no): ").lower()
            if return_choice == 'yes':
                break

    def handle_category(self, user, category_name):
        if category_name not in self.categories:
            print("Category not found.")
            return
        
        while True:
            self.categories[category_name].show_products()
            product_name = input(f"Enter product name from {category_name} category to add to cart (or 'back' to return): ")
            if product_name.lower() == 'back':
                break
            
            product = next((p for p in self.categories[category_name].products if p.name == product_name), None)
            if product:
                user.cart.add_to_cart(product)
                print(f"{product_name} added to your cart.")
            else:
                print("Product not found.")
            
            more = input("Do you want to add more products? (yes/no): ").lower()
            if more != 'yes':
                user.generate_bill()
                break

    def handle_staff(self):
        staff_id = input("Enter staff ID: ")
        password = input("Enter password: ")
        staff = Staff(staff_id, staff_id[-4:])

        if staff.verify_credentials(staff_id, password):
            print("Login successful")
            while True:
                print("Choose an operation:")
                print("1. Add product")
                print("2. View income")
                print("3. View user data")
                print("4. View stock graph")
                print("5. Exit")
                choice = input("Enter choice: ")

                actions = {
                    '1': lambda: self.add_product_by_staff(staff),
                    '2': lambda: staff.view_income([1000, 1500, 1200, 2000]),
                    '3': lambda: self.view_user_data_by_staff(staff),
                    '4': lambda: staff.view_stock_graph(self.categories),
                    '5': lambda: "exit"
                }

                action = actions.get(choice)
                if action:
                    if action == "exit":
                        break
                    action()
                    return_choice = input("Return to login panel? (yes/no): ").lower()
                    if return_choice == 'yes':
                        break
                else:
                    print("Invalid option.")
        else:
            print("Invalid credentials.")

    def add_product_by_staff(self, staff):
        print("Select a category to add a product:")
        for category in self.categories:
            print(f"- {category}")
        category_name = input("Enter category: ")
        if category_name in self.categories:
            product_name = input("Enter product name: ")
            try:
                product_price = float(input("Enter product price: "))
                new_product = Product(product_name, product_price)
                staff.add_product(self.categories[category_name], new_product)
                print(f"Product {product_name} added to {category_name} category.")
            except ValueError:
                print("Invalid price entered. Product not added.")
        else:
            print("Invalid category.")

    def view_user_data_by_staff(self, staff):
        user_name = input("Enter the user's name to view data: ")
        user = self.users.get(user_name)
        staff.view_user_data(user)

def main():
    shopping_system = ShoppingSystem()
    while True:
        print("\n--- Shopping System ---")
        role = input("Staff or User (or 'exit' to quit): ").lower()
        
        if role == 'user':
            shopping_system.handle_user()
        elif role == 'staff':
            shopping_system.handle_staff()
        elif role == 'exit':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid role. Please enter 'staff', 'user', or 'exit'.")

main()