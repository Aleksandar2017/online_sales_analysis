"""
Main script for the online sales analysis project.

This version demonstrates updated product data before merging
shopping cart functionality.
"""

from product import Product
from product_manager import ProductManager


def main() -> None:
    """Run the updated product manager demonstration."""
    manager = ProductManager()

    manager.add_product(Product("Gaming Laptop", 1500.00, 3))
    manager.add_product(Product("Bluetooth Mouse", 30.00, 10))
    manager.add_product(Product("Mechanical Keyboard", 80.00, 8))

    print("Product manager data was updated successfully.")


if __name__ == "__main__":
    main()