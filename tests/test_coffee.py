import pytest
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

class TestCoffee:
    def test_coffee_creation(self):
        coffee = Coffee("Espresso")
        assert coffee.name == "Espresso"
    
    def test_coffee_name_immutable(self):
        coffee = Coffee("Latte")
        with pytest.raises(Exception):
            coffee.name = "New Name"
    
    def test_coffee_orders(self):
        customer = Customer("Alice")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        assert order in coffee.orders()
    
    def test_num_orders(self):
        coffee = Coffee("Espresso")
        customer1 = Customer("Alice")
        customer2 = Customer("Bob")
        Order(customer1, coffee, 5.0)
        Order(customer2, coffee, 5.0)
        
        assert coffee.num_orders() == 2
    
    def test_average_price(self):
        coffee = Coffee("Espresso")
        customer = Customer("Alice")
        Order(customer, coffee, 4.0)
        Order(customer, coffee, 6.0)
        
        assert coffee.average_price() == 5.0