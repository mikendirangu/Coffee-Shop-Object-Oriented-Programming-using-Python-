import pytest
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

class TestCustomer:
    def test_customer_creation(self):
        customer = Customer("John")
        assert customer.name == "John"
    
    def test_invalid_name_length(self):
        with pytest.raises(Exception):
            Customer("")  # Too short
        
        with pytest.raises(Exception):
            Customer("ThisNameIsWayTooLong")  # Too long
    
    def test_customer_orders(self):
        customer = Customer("Alice")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        assert order in customer.orders()
    
    def test_customer_coffees(self):
        customer = Customer("Bob")
        coffee1 = Coffee("Espresso")
        coffee2 = Coffee("Latte")
        Order(customer, coffee1, 5.0)
        Order(customer, coffee2, 6.0)
        
        coffees = customer.coffees()
        assert len(coffees) == 2
        assert coffee1 in coffees
        assert coffee2 in coffees