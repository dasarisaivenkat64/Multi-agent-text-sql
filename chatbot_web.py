"""
Web interface for the Text2SQL chatbot using Streamlit
"""
import streamlit as st
from core.orchestrator import Orchestrator
import os
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Text2SQL Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []


def initialize_orchestrator():
    """Initialize orchestrator if not already done"""
    if st.session_state.orchestrator is None:
        try:
            st.session_state.orchestrator = Orchestrator()
        except Exception as e:
            st.error(f"Failed to initialize orchestrator: {str(e)}")
            return False
    return True


def main():
    """Main Streamlit app"""
    st.title("🤖 Multi-Agent Text2SQL Chatbot")
    st.markdown("**E-commerce Database Query Assistant**")
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ Please set your OPENAI_API_KEY in the .env file")
        st.stop()
    
    # Initialize orchestrator
    if not initialize_orchestrator():
        st.stop()
    
    # Sidebar
    with st.sidebar:
        st.header("📊 Database Schema")
        st.markdown("""
        **Tables:**
        - `categories`: id, name, description
        - `products`: id, name, description, price, category_id, stock_quantity, created_at
        - `customers`: id, name, email, phone, address, created_at
        - `orders`: id, customer_id, order_date, total_amount, status, shipping_address
        - `order_items`: id, order_id, product_id, quantity, price
        - `reviews`: id, product_id, customer_id, rating, comment, created_at
        """)
        
        st.header("💡 Example Queries")
        example_queries = [
            "Show me all products in the Electronics category",
            "What are the top 5 best-selling products?",
            "Find customers who spent more than $1000",
            "List all orders from last month",
            "What's the average order value?",
            "Show me products with low stock (less than 50)"
        ]
        
        for query in example_queries:
            if st.button(query, key=f"example_{query}", use_container_width=True):
                st.session_state.user_input = query
        
        if st.button("🗑️ Clear Chat History"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Main chat interface
    st.header("💬 Chat")
    
    # Display chat history
    for i, chat in enumerate(st.session_state.chat_history):
        with st.chat_message("user"):
            st.write(chat['query'])
        
        with st.chat_message("assistant"):
            st.write(chat['response'])
            
            if chat.get('sql_query'):
                with st.expander("🔍 View SQL Query"):
                    st.code(chat['sql_query'], language='sql')
            
            if chat.get('row_count', 0) > 0:
                st.caption(f"📊 {chat['row_count']} rows returned")
            
            if chat.get('error'):
                st.error(f"Error: {chat['error']}")
    
    # User input
    user_input = st.chat_input("Ask a question about the database...")
    
    if user_input:
        # Add user message to history
        st.session_state.chat_history.append({
            'query': user_input,
            'response': '',
            'sql_query': None,
            'row_count': 0
        })
        
        # Process query
        with st.spinner("Processing your query..."):
            result = st.session_state.orchestrator.process_query(user_input)
        
        # Update chat history
        st.session_state.chat_history[-1].update({
            'response': result['response'],
            'sql_query': result.get('sql_query'),
            'row_count': result.get('row_count', 0),
            'error': result.get('error')
        })
        
        st.rerun()


if __name__ == "__main__":
    main()
