class Product:

    def __init__(self,
                 name: str,
                 category: str,
                 price: float,
                 inventory: int,
                 product_id: int | None = None,
                 ):

        if not name.strip():
            raise ValueError("Name cannot be empty.")

        if not category.strip():
            raise ValueError("Category cannot be empty.")

        if price <= 0:
            raise ValueError("Price must be greater than zero.")

        if inventory < 0:
            raise ValueError("Inventory cannot be negative.")

        self.name = name
        self.category = category
        self.price = price
        self.inventory = inventory
        self.product_id = product_id


    def increase_price(self, amount: float) -> None:
        """Increase the product price by the specified amount."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        self.price += amount

    def decrease_price(self, amount: float) -> None:
        """Decrease the product price by the specified amount."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if self.price - amount <= 0:
            raise ValueError("Price must be greater than zero.")

        self.price -= amount

    def increase_inventory(self, quantity: int) -> None:
        """Increase the inventory by the specified quantity."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        self.inventory += quantity

    def decrease_inventory(self, quantity: int) -> None:
        """Decrease the inventory by the specified quantity."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > self.inventory:
            raise ValueError("Quantity cannot be greater than the inventory.")

        self.inventory -= quantity