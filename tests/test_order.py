import pytest
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

class TestOrder:
    def test_order_creation(self):
        customer = Customer("Alice")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        assert order.price == 5.0
        assert order.customer == customer
        assert order.coffee == coffee
    
    def test_invalid_price_range(self):
        customer = Customer("Alice")
        coffee = Coffee("Espresso")
        
        with pytest.raises(Exception):
            Order(customer, coffee, 0.5)  # Too low
        
        with pytest.raises(Exception):
            Order(customer, coffee, 15.0)  # Too high
    
    def test_price_immutable(self):
        customer = Customer("Alice")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        with pytest.raises(Exception):
            order.price = 6.0