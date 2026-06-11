"""
Shopping cart module.

This module defines the Cart class used for managing products
selected by a customer.
"""

from product import Product


class Cart:
    """Represents a customer shopping cart."""

    def __init__(self) -> None:
        """Initialize an empty cart."""
        self.cart_items: list[Product] = []

    def add_to_cart(self, product: Product) -> None:
        """
        Add a product to the cart.
        """
        self.cart_items.append(product)

    def calculate_total(self) -> float:
        """
        Calculate total checkout value.
        """
        total = 0.0

        for product in self.cart_items:
            total += product.price

        return total

    def display_cart(self) -> None:
        """Display all products currently in the cart."""
        if not self.cart_items:
            print("Cart is empty.")
            return

        for product in self.cart_items:
            print(f"- {product.name}: ${product.price:.2f}")