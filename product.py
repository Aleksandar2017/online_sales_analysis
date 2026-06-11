"""
Product model for the online sales analysis project.

This module defines the Product class used to represent items
available in the store inventory.
"""


class Product:
    """Represents a single product in the inventory."""

    def __init__(self, name: str, price: float, quantity: int) -> None:
        """
        Initialize a product with name, price and quantity.

        Args:
            name: Product name.
            price: Product price.
            quantity: Available quantity in stock.
        """
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self) -> None:
        """Print product information in a readable format."""
        print(
            f"Product: {self.name} | "
            f"Price: ${self.price:.2f} | "
            f"Quantity: {self.quantity}"
        )

    def update_quantity(self, new_quantity: int) -> None:
        """
        Update the available quantity of the product.

        Args:
            new_quantity: New quantity value.
        """
        self.quantity = new_quantity