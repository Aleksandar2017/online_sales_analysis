"""
Main script for the online sales analysis project.

This script demonstrates product creation, inventory management
and total inventory value calculation.
"""

from product import Product
from product_manager import ProductManager


def main() -> None:
    """Run the product inventory demonstration."""
    manager = ProductManager()

    manager.add_product(Product("Laptop", 1200.00, 5))
    manager.add_product(Product("Wireless Mouse", 25.50, 20))
    manager.add_product(Product("Keyboard", 45.00, 15))

    print("Available products:")
    manager.display_products()

    total_value = manager.calculate_total_inventory_value()
    print(f"\nTotal inventory value: ${total_value:.2f}")


if __name__ == "__main__":
    main()