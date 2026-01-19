# Multi-Agent Text2SQL Chatbot for E-commerce Database

An intelligent chatbot system that converts natural language queries into SQL using a multi-agent architecture. The system uses specialized AI agents to plan, generate, validate, execute, and format SQL queries for an e-commerce database.

## Features

- **Multi-Agent Architecture**: Specialized agents for different tasks
  - **Planner Agent**: Understands user intent and creates query plans
  - **SQL Generator Agent**: Converts natural language to SQL
  - **Validator Agent**: Validates SQL syntax and prevents malicious queries
  - **Executor Agent**: Executes SQL queries safely
  - **Response Formatter Agent**: Formats results in natural language

- **E-commerce Database**: Pre-configured database with:
  - Products, Customers, Orders, Order Items
  - Categories, Reviews, Inventory

- **Safety Features**: SQL injection prevention, query validation, error handling

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Add your OpenAI API key to .env
OPENAI_API_KEY=your_api_key_here
# Optionally specify the model (defaults to gpt-3.5-turbo)
OPENAI_MODEL=gpt-3.5-turbo
```

**Note:** The default model is `gpt-3.5-turbo` for wider availability. If you have access to GPT-4, you can set `OPENAI_MODEL=gpt-4` in your `.env` file.

4. Initialize the database:
```bash
python setup_database.py
```

## Usage

### CLI Interface
```bash
python chatbot_cli.py
```

### Web Interface (Streamlit)
```bash
streamlit run chatbot_web.py
```

The web interface will open in your browser at `http://localhost:8501`

## Project Structure

```
project/
├── agents/
│   ├── __init__.py
│   ├── planner_agent.py
│   ├── sql_generator_agent.py
│   ├── validator_agent.py
│   ├── executor_agent.py
│   └── response_formatter_agent.py
├── database/
│   ├── __init__.py
│   ├── models.py
│   ├── setup.py
│   └── sample_data.py
├── core/
│   ├── __init__.py
│   ├── orchestrator.py
│   └── database_manager.py
├── chatbot_cli.py
├── chatbot_web.py
├── setup_database.py
├── requirements.txt
├── QUICKSTART.md
└── README.md
```

## Example Queries

- "Show me all products in the Electronics category"
- "What are the top 5 best-selling products?"
- "Find customers who spent more than $1000"
- "List all orders from last month"
- "What's the average order value?"

## License

MIT
