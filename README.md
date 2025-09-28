## Coffee-Shop-Object-Oriented-Programming-using-Python-

A Python Object-Oriented Programming project that demonstrates class relationships, data encapsulation, and validation using properties.

## 📋 Project Overview

This project implements a simplified coffee shop management system with three core classes:
- **Customer** - Manages customer data and order history
- **Coffee** - Represents coffee types with immutable names  
- **Order** - Connects customers to coffees with validated pricing

A Python Object-Oriented Programming project that demonstrates class relationships, data encapsulation, and validation using properties.

## Project Structure

coffee-shop-system/
├── coffee_shop/ # Main package
│ ├── init.py
│ ├── customer.py # Customer class
│ ├── coffee.py # Coffee class
│ └── order.py # Order class
├── tests/ # Test suite
│ ├── test_customer.py
│ ├── test_coffee.py
│ └── test_order.py
├── requirements.txt # Dependencies
├── debug.py # Interactive debugging
└── README.md

## Features

- **Customer Management**: Create customers with validated names
- **Coffee Menu**: Manage coffee types with immutable names
- **Order System**: Link customers to coffees with price validation
- **Data Validation**: Using Python properties and setters
- **Relationship Tracking**: Customers can see their coffee history, coffees can see their customers

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/coffee-shop-oop-python.git
cd coffee-shop-oop-python


## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/coffee-shop-oop-python.git
cd coffee-shop-oop-python

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt

Running the Project
Run tests:

bash
pytest
