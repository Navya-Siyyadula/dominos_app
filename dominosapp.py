import random

class Dominos:
    menu = {
        'veg': {
            'margarita': 129,
            'cheese_and_corn': 169
        },
        'non_veg': {
            'chicken_bbq': 199,
            'pepperoni': 219
        },
        'snacks': {
            'garlic_bread': 89,
            'potato_wedges': 99
        },
        'desserts': {
            'chocolate_lava_cake': 149,
            'ice_cream': 79
        },
        'drinks': {
            'pepsi': 49,
            'sprite': 49
        }
    }

    def __init__(self, username, email, phone):
        self.username = username
        self.email = email
        self.phone = phone
        self.logged_in = True
        self.cart = {}  # key: (category, item), value: quantity

    @staticmethod
    def valid_otp():
        """Generate OTP and validate user input."""
        otp = random.randint(1000, 2000)
        print("Your OTP is:", otp)
        try:
            entered = int(input("Enter the OTP: "))
        except ValueError:
            print("Invalid input. OTP must be integer.")
            return False
        if entered == otp:
            print("Login successful.")
            return True
        else:
            print("OTP did not match.")
            return False

    def login(self):
        """Allow login via phone or email."""
        print("\nLogin Options:")
        print("1: Login with Email")
        print("2: Login with Phone")

        choice = input("Enter option (1 or 2): ").strip()
        if choice == '1':
            email_input = input("Enter your email: ").strip()
            if email_input == self.email:
                if self.valid_otp():
                    self.logged_in = True
                else:
                    print("Failed to validate OTP. Try again.")
            else:
                print("Email does not match our records.")
        elif choice == '2':
            phone_input = input("Enter your phone number: ").strip()
            if phone_input == str(self.phone):
                if self.valid_otp():
                    self.logged_in = True
                else:
                    print("Failed to validate OTP. Try again.")
            else:
                print("Phone number does not match our records.")
        else:
            print("Invalid choice. Please enter 1 or 2.")

    def order(self):
        """Take orders, add to cart, or go back."""
        while True:
            print("\nMenu Categories:")
            for category in self.menu:
                print(f" - {category} ({len(self.menu[category])} items)")

            cat = input("Enter the category (or 'back' to return): ").strip().lower()
            if cat == 'back':
                return  # go back to main menu
            if cat not in self.menu:
                print("Invalid category. Please try again.")
                continue
            if not self.menu[cat]:
                print(f"Sorry, no items in '{cat}' category currently.")
                continue

            print(f"\nItems in {cat}:")
            for item, price in self.menu[cat].items():
                print(f"   {item} — ₹{price}")

            item_choice = input("Enter the item you want (or 'back' to choose category again): ").strip().lower()
            if item_choice == 'back':
                continue
            if item_choice not in self.menu[cat]:
                print("Invalid item name. Please try again.")
                continue

            try:
                qty = int(input("Enter the quantity: "))
            except ValueError:
                print("Quantity must be an integer. Try again.")
                continue
            if qty <= 0:
                print("Quantity must be at least 1.")
                continue

            key = (cat, item_choice)
            if key in self.cart:
                self.cart[key] += qty
            else:
                self.cart[key] = qty
            print(f"Added {qty} x {item_choice} to cart.")

            more = input("Do you want to add more items? (y/n): ").strip().lower()
            if more != 'y':
                break  # exit ordering

    def show_cart(self):
        """Show cart contents and place order if user confirms."""
        if not self.cart:
            print("\nYour cart is empty.")
            return

        print("\nYour Cart:")
        total_price = 0
        for (cat, item), qty in self.cart.items():
            price = self.menu[cat][item]
            item_total = price * qty
            print(f" - {item} ({cat}) x {qty} @ ₹{price} each = ₹{item_total}")
            total_price += item_total

        print(f"\nTotal Amount: ₹{total_price}")

        choice = input("Do you want to place the order? (y/n): ").strip().lower()
        if choice == 'y':
            print("Thank you!!! Your order has been placed and will arrive soon.")
            self.cart.clear()
        else:
            print("You can continue shopping or modify your cart later.")

    def logout(self):
        """Logout user and exit."""
        print(f"\nGoodbye, {self.username}! You have been logged out.")
        self.logged_in = False

    def run(self):
        """Main loop of the application."""
        while True:
            if not self.logged_in:
                self.login()
            if self.logged_in:
                print("\n" + "-"*50)
                print(f"Welcome to Dominos, {self.username}!")
                print("1: Order")
                print("2: Show Cart")
                print("3: Logout / Exit")
                choice = input("Enter choice (1-3): ").strip()
                if choice == '1':
                    self.order()
                elif choice == '2':
                    self.show_cart()
                elif choice == '3':
                    self.logout()
                    break
                else:
                    print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    # Example usage
    user1 = Dominos("Navya", "navya19@gmail.com", "9876536626")
    user1.run()
