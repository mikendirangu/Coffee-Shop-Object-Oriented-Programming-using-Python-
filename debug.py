import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

def debug_session():
    # Create some sample data for testing
    customer1 = Customer("Mike")
    customer2 = Customer("cheza")
    
    coffee1 = Coffee("Espresso")
    coffee2 = Coffee("Latte")
    
    order1 = Order(customer1, coffee1, 5.0)
    order2 = Order(customer1, coffee2, 6.5)
    order3 = Order(customer2, coffee1, 5.0)
    
    print("Debug session started!")
    print(f"Customer: {customer1.name}")
    print(f"Coffees ordered: {[coffee.name for coffee in customer1.coffees()]}")
    print(f"Espresso orders: {coffee1.num_orders()}")
    print(f"Average price for Espresso: ${coffee1.average_price():.2f}")
    
    # Start interactive debugging
    import ipdb; ipdb.set_trace()

if __name__ == "__main__":
    debug_session()