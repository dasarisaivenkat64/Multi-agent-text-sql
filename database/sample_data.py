"""
Generate sample data for the e-commerce database
"""
from database.models import (
    Category, Product, Customer, Order, OrderItem, Review
)
from database.setup import get_session
from datetime import datetime, timedelta
import random


def generate_sample_data():
    """Generate sample data for testing"""
    session = get_session()
    
    try:
        # Clear existing data
        session.query(OrderItem).delete()
        session.query(Review).delete()
        session.query(Order).delete()
        session.query(Product).delete()
        session.query(Customer).delete()
        session.query(Category).delete()
        session.commit()
        
        # Create Categories
        categories_data = [
            {"name": "Electronics", "description": "Electronic devices and gadgets"},
            {"name": "Clothing", "description": "Apparel and fashion items"},
            {"name": "Books", "description": "Books and literature"},
            {"name": "Home & Garden", "description": "Home improvement and garden supplies"},
            {"name": "Sports", "description": "Sports equipment and accessories"},
        ]
        
        categories = []
        for cat_data in categories_data:
            category = Category(**cat_data)
            session.add(category)
            categories.append(category)
        session.commit()
        
        # Create Products
        products_data = [
            {"name": "Laptop Pro 15", "description": "High-performance laptop", "price": 1299.99, "stock_quantity": 50, "category_id": 1},
            {"name": "Wireless Mouse", "description": "Ergonomic wireless mouse", "price": 29.99, "stock_quantity": 200, "category_id": 1},
            {"name": "Smartphone X", "description": "Latest smartphone model", "price": 899.99, "stock_quantity": 100, "category_id": 1},
            {"name": "Cotton T-Shirt", "description": "Comfortable cotton t-shirt", "price": 19.99, "stock_quantity": 300, "category_id": 2},
            {"name": "Jeans Classic", "description": "Classic fit jeans", "price": 49.99, "stock_quantity": 150, "category_id": 2},
            {"name": "Python Programming", "description": "Learn Python programming", "price": 39.99, "stock_quantity": 80, "category_id": 3},
            {"name": "Data Science Guide", "description": "Complete data science handbook", "price": 49.99, "stock_quantity": 60, "category_id": 3},
            {"name": "Garden Tools Set", "description": "Complete garden tool set", "price": 79.99, "stock_quantity": 40, "category_id": 4},
            {"name": "Yoga Mat", "description": "Premium yoga mat", "price": 24.99, "stock_quantity": 120, "category_id": 5},
            {"name": "Running Shoes", "description": "Professional running shoes", "price": 89.99, "stock_quantity": 90, "category_id": 5},
        ]
        
        products = []
        for prod_data in products_data:
            product = Product(**prod_data)
            session.add(product)
            products.append(product)
        session.commit()
        
        # Create Customers
        customers_data = [
            {"name": "John Doe", "email": "john@example.com", "phone": "555-0101", "address": "123 Main St"},
            {"name": "Jane Smith", "email": "jane@example.com", "phone": "555-0102", "address": "456 Oak Ave"},
            {"name": "Bob Johnson", "email": "bob@example.com", "phone": "555-0103", "address": "789 Pine Rd"},
            {"name": "Alice Williams", "email": "alice@example.com", "phone": "555-0104", "address": "321 Elm St"},
            {"name": "Charlie Brown", "email": "charlie@example.com", "phone": "555-0105", "address": "654 Maple Dr"},
        ]
        
        customers = []
        for cust_data in customers_data:
            customer = Customer(**cust_data)
            session.add(customer)
            customers.append(customer)
        session.commit()
        
        # Create Orders
        statuses = ['pending', 'completed', 'cancelled']
        for i in range(20):
            customer = random.choice(customers)
            order_date = datetime.utcnow() - timedelta(days=random.randint(0, 90))
            order = Order(
                customer_id=customer.id,
                order_date=order_date,
                total_amount=0,  # Will calculate
                status=random.choice(statuses),
                shipping_address=customer.address
            )
            session.add(order)
            session.flush()
            
            # Create Order Items
            num_items = random.randint(1, 4)
            selected_products = random.sample(products, min(num_items, len(products)))
            total = 0
            
            for product in selected_products:
                quantity = random.randint(1, 3)
                price = product.price
                total += price * quantity
                
                order_item = OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    quantity=quantity,
                    price=price
                )
                session.add(order_item)
            
            order.total_amount = total
            session.commit()
        
        # Create Reviews
        for product in products[:8]:  # Reviews for first 8 products
            num_reviews = random.randint(2, 5)
            for _ in range(num_reviews):
                customer = random.choice(customers)
                review = Review(
                    product_id=product.id,
                    customer_id=customer.id,
                    rating=random.randint(3, 5),
                    comment=f"Great product! Highly recommend.",
                    created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
                )
                session.add(review)
        
        session.commit()
        print("Sample data generated successfully!")
        print(f"- {len(categories)} categories")
        print(f"- {len(products)} products")
        print(f"- {len(customers)} customers")
        print(f"- {session.query(Order).count()} orders")
        print(f"- {session.query(Review).count()} reviews")
        
    except Exception as e:
        session.rollback()
        print(f"Error generating sample data: {e}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    generate_sample_data()
