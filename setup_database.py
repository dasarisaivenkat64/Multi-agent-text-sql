"""
Setup script to initialize the database
"""
from database.setup import create_database
from database.sample_data import generate_sample_data


def main():
    print("Setting up e-commerce database...")
    print("=" * 50)
    
    # Create database and tables
    print("\n1. Creating database schema...")
    create_database()
    
    # Generate sample data
    print("\n2. Generating sample data...")
    generate_sample_data()
    
    print("\n" + "=" * 50)
    print("Database setup complete!")
    print("\nYou can now run the chatbot:")
    print("  - CLI: python chatbot_cli.py")
    print("  - Web: streamlit run chatbot_web.py")


if __name__ == "__main__":
    main()
