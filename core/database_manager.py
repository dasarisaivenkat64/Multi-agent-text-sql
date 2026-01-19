"""
Database manager for safe SQL execution
"""
from database.setup import get_session
from sqlalchemy import text
import re


class DatabaseManager:
    """Manages database connections and safe query execution"""
    
    def __init__(self):
        self.session = get_session()
        self.allowed_tables = {
            'categories', 'products', 'customers', 'orders', 
            'order_items', 'reviews'
        }
    
    def execute_query(self, sql_query: str):
        """
        Execute SQL query safely
        Only allows SELECT statements
        """
        # Remove comments and normalize whitespace
        sql_query = re.sub(r'--.*?\n', '', sql_query)
        sql_query = re.sub(r'/\*.*?\*/', '', sql_query, flags=re.DOTALL)
        sql_query = ' '.join(sql_query.split())
        
        # Check if it's a SELECT query
        sql_upper = sql_query.strip().upper()
        if not sql_upper.startswith('SELECT'):
            raise ValueError("Only SELECT queries are allowed")
        
        # Check for dangerous keywords
        dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 
                            'CREATE', 'TRUNCATE', 'EXEC', 'EXECUTE']
        for keyword in dangerous_keywords:
            if keyword in sql_upper:
                raise ValueError(f"Dangerous keyword '{keyword}' is not allowed")
        
        try:
            result = self.session.execute(text(sql_query))
            columns = result.keys()
            rows = result.fetchall()
            
            # Convert to list of dictionaries
            data = []
            for row in rows:
                data.append(dict(zip(columns, row)))
            
            return data
        except Exception as e:
            raise Exception(f"Query execution error: {str(e)}")
    
    def get_schema_info(self):
        """Get database schema information"""
        schema_info = {
            'categories': ['id', 'name', 'description'],
            'products': ['id', 'name', 'description', 'price', 'category_id', 'stock_quantity', 'created_at'],
            'customers': ['id', 'name', 'email', 'phone', 'address', 'created_at'],
            'orders': ['id', 'customer_id', 'order_date', 'total_amount', 'status', 'shipping_address'],
            'order_items': ['id', 'order_id', 'product_id', 'quantity', 'price'],
            'reviews': ['id', 'product_id', 'customer_id', 'rating', 'comment', 'created_at']
        }
        return schema_info
    
    def close(self):
        """Close database session"""
        if self.session:
            self.session.close()
