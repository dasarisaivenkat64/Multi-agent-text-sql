# Quick Start Guide

## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Setup Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
DATABASE_URL=sqlite:///ecommerce.db
# Optionally specify the model (defaults to gpt-3.5-turbo)
OPENAI_MODEL=gpt-3.5-turbo
```

**Note:** The default model is `gpt-3.5-turbo` which is widely available. If you have GPT-4 access, you can use `OPENAI_MODEL=gpt-4`.

### 3. Initialize Database

```bash
python setup_database.py
```

This will:
- Create the database schema
- Generate sample data (categories, products, customers, orders, etc.)

### 4. Run the Chatbot

**Option A: CLI Interface**
```bash
python chatbot_cli.py
```

**Option B: Web Interface (Streamlit)**
```bash
streamlit run chatbot_web.py
```

## Example Queries

Try these queries to test the system:

1. **Simple queries:**
   - "Show me all products"
   - "List all customers"
   - "What are all the categories?"

2. **Filtered queries:**
   - "Show me products in the Electronics category"
   - "Find products with price less than 50"
   - "Show me customers from New York"

3. **Aggregation queries:**
   - "What's the total revenue?"
   - "What's the average order value?"
   - "How many products are in each category?"

4. **Complex queries:**
   - "Show me the top 5 best-selling products"
   - "Find customers who spent more than $1000"
   - "What products have the highest ratings?"

5. **Join queries:**
   - "Show me all orders with customer names"
   - "List products with their category names"
   - "Show me order details with product information"

## Troubleshooting

### Issue: "OPENAI_API_KEY not found"
- Make sure you've created a `.env` file with your API key
- Verify the key is correct and has sufficient credits

### Issue: "Database not found"
- Run `python setup_database.py` to initialize the database

### Issue: "Module not found"
- Make sure all dependencies are installed: `pip install -r requirements.txt`

### Issue: "Model not found" or "404 Not Found" error
- The default model is `gpt-3.5-turbo`. If you see a 404 error, it means the model specified doesn't exist or you don't have access
- Try setting `OPENAI_MODEL=gpt-3.5-turbo` in your `.env` file (this is the default)
- If you want to use GPT-4, make sure you have access and set `OPENAI_MODEL=gpt-4`

### Issue: SQL generation errors
- Check that your OpenAI API key is valid
- Verify you have access to the specified model
- Check your API usage limits

## Architecture Overview

The system uses a multi-agent architecture:

1. **Planner Agent**: Analyzes user intent and creates a query plan
2. **SQL Generator Agent**: Converts the plan into SQL
3. **Validator Agent**: Validates SQL for safety and syntax
4. **Executor Agent**: Executes the SQL query
5. **Response Formatter Agent**: Formats results in natural language

## Safety Features

- Only SELECT queries are allowed
- Dangerous SQL keywords are blocked
- SQL injection patterns are detected
- Query validation before execution
