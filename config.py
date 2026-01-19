"""
Configuration file for the Text2SQL chatbot
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# Default to gpt-3.5-turbo for wider availability, can override with OPENAI_MODEL env var
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# Log the model being used (helpful for debugging)
if OPENAI_MODEL == "gpt-4":
    import warnings
    warnings.warn(
        "Using gpt-4 model. If you get 404 errors, you may not have access. "
        "Set OPENAI_MODEL=gpt-3.5-turbo in your .env file or remove it to use the default."
    )

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///ecommerce.db")

# Detect database type from URL
if DATABASE_URL.startswith("sqlite"):
    DATABASE_TYPE = "SQLite"
elif DATABASE_URL.startswith("postgresql") or DATABASE_URL.startswith("postgres"):
    DATABASE_TYPE = "PostgreSQL"
elif DATABASE_URL.startswith("mysql"):
    DATABASE_TYPE = "MySQL"
else:
    DATABASE_TYPE = "SQLite"  # Default to SQLite

# Agent Configuration
PLANNER_TEMPERATURE = 0.1
SQL_GENERATOR_TEMPERATURE = 0.1
VALIDATOR_TEMPERATURE = 0.1
FORMATTER_TEMPERATURE = 0.3

# Safety Configuration
ALLOWED_TABLES = {
    'categories', 'products', 'customers', 'orders', 
    'order_items', 'reviews'
}

DANGEROUS_KEYWORDS = {
    'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 
    'CREATE', 'TRUNCATE', 'EXEC', 'EXECUTE', 'GRANT', 'REVOKE'
}
