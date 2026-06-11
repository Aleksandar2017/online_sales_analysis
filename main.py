"""
Main script for the online sales analysis project.

This script demonstrates updated product data and shopping cart
functionality after resolving a merge conflict.
"""

from cart import Cart
from product import Product
from product_manager import ProductManager


def main() -> None:
    """Run the final product manager and cart demonstration."""
    manager = ProductManager()

    manager.add_product(Product("Gaming Laptop", 1500.00, 3))
    manager.add_product(Product("Bluetooth Mouse", 30.00, 10))
    manager.add_product(Product("Mechanical Keyboard", 80.00, 8))

    print("Product manager data was updated successfully.")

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