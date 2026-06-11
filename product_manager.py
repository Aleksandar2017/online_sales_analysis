"""
Product manager module.

This module contains the ProductManager class, responsible for
managing the available inventory.
"""

from product import Product


class ProductManager:
    """Manages a list of available products."""

    def __init__(self) -> None:
        """Initialize an empty product list."""
        self.products: list[Product] = []

    def add_product(self, product: Product) -> None:
        """
        Add a product to the inventory.

        Args:
            product: Product instance to be added.
        """
        self.products.append(product)
        
    def remove_product_by_name(self, product_name: str) -> bool:
        """
        Remove a product from the inventory by product name.

        Args:
            product_name: Name of the product to remove.

        Returns:
            True if the product was removed, otherwise False.
        """
        for product in self.products:
            if product.name.lower() == product_name.lower():
                self.products.remove(product)
                return True

        return False

    def display_products(self) -> None:
        """Display all available products."""
        if not self.products:
            print("No products available.")
            return

        for product in self.products:
            product.display_info()

    def calculate_total_inventory_value(self) -> float:
        """
        Calculate the total value of all products in inventory.

        Returns:
            Total inventory value.
        """
        total = 0.0

        for product in self.products:
            total += product.price * product.quantity

        return total