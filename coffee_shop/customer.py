class Customer:
    all_customers = []
    
    def __init__(self, name):
        self._name = None
        self.name = name
        Customer.all_customers.append(self)
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Name must be a string")
        if not 1 <= len(value) <= 15:
            raise Exception("Name must be between 1 and 15 characters")
        self._name = value
    
    def orders(self):
        from coffee_shop.order import Order
        return [order for order in Order.all_orders if order.customer == self]
    
    def coffees(self):
        return list({order.coffee for order in self.orders()})
    
    def create_order(self, coffee, price):
        from coffee_shop.order import Order
        return Order(self, coffee, price)