"""
Main script for the online sales analysis project.

This script demonstrates product inventory management and
shopping cart functionality.
"""

from cart import Cart
from product import Product
from product_manager import ProductManager


def main() -> None:
    """Run the product inventory and shopping cart demonstration."""
    manager = ProductManager()

    manager.add_product(Product("Laptop", 1200.00, 5))
    manager.add_product(Product("Wireless Mouse", 25.50, 20))
    manager.add_product(Product("Keyboard", 45.00, 15))

    print("Available products:")
    manager.display_products()

    total_value = manager.calculate_total_inventory_value()
    print(f"\nTotal inventory value: ${total_value:.2f}")

    # Shopping cart
    cart = Cart()

    cart.add_to_cart(manager.products[0])
    cart.add_to_cart(manager.products[1])
    cart.add_to_cart(manager.products[2])

    print("\nCart contents:")
    cart.display_cart()

    checkout_total = cart.calculate_total()
    print(f"\nCheckout total: ${checkout_total:.2f}")


if __name__ == "__main__":
    main()