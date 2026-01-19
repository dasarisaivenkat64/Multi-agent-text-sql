"""
SQL Generator Agent: Converts query plans to SQL
"""
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
import json
import config

load_dotenv()


class SQLGeneratorAgent:
    """Agent that generates SQL queries from query plans"""
    
    def __init__(self):
        # Ensure config is loaded
        import config
        model = config.OPENAI_MODEL
        import logging
        logging.info(f"SQLGeneratorAgent using model: {model}")
        
        self.llm = ChatOpenAI(
            model=model,
            temperature=config.SQL_GENERATOR_TEMPERATURE,
            api_key=config.OPENAI_API_KEY
        )
    
    def generate_sql(self, query_plan: dict, schema_info: dict) -> str:
        """
        Generate SQL query from query plan
        
        Args:
            query_plan: Plan from PlannerAgent
            schema_info: Database schema information
            
        Returns:
            SQL query string
        """
        schema_str = self._format_schema(schema_info)
        plan_str = json.dumps(query_plan, indent=2)
        
        # Get database-specific instructions
        db_type = config.DATABASE_TYPE
        db_specific_rules = self._get_database_specific_rules(db_type)
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", f"""You are a SQL query generator. Generate a valid SQL query based on the query plan.

IMPORTANT: You are generating SQL for {db_type} database. Use {db_type} syntax only!

Database Schema:
{{schema}}

Query Plan:
{{plan}}

Rules:
1. Only use SELECT statements
2. Use proper JOIN syntax
3. Use proper WHERE clauses for filters
4. Use proper GROUP BY for aggregations
5. Use proper ORDER BY for sorting
6. Use proper table aliases
7. Return ONLY the SQL query, no explanations
8. {db_specific_rules}

Example output format:
SELECT column1, column2 FROM table1 WHERE condition ORDER BY column1 DESC;"""),
            ("human", "Generate the SQL query:")
        ])
        
        try:
            messages = prompt.format_messages(schema=schema_str, plan=plan_str)
            response = self.llm.invoke(messages)
            
            # Extract SQL from response
            sql = response.content if hasattr(response, 'content') else str(response)
            sql = sql.strip()
            
            # Remove markdown code blocks if present
            if sql.startswith("```sql"):
                sql = sql[6:]
            if sql.startswith("```"):
                sql = sql[3:]
            if sql.endswith("```"):
                sql = sql[:-3]
            sql = sql.strip()
            
            # Ensure it ends with semicolon
            if not sql.endswith(';'):
                sql += ';'
            
            return sql
        except Exception as e:
            raise Exception(f"SQL generation error: {str(e)}")
    
    def _format_schema(self, schema_info: dict) -> str:
        """Format schema information as string"""
        schema_str = ""
        for table, columns in schema_info.items():
            schema_str += f"\n{table}: {', '.join(columns)}"
        return schema_str
    
    def _get_database_specific_rules(self, db_type: str) -> str:
        """Get database-specific SQL rules"""
        if db_type == "SQLite":
            return """Use SQLite-specific functions:
- For dates: Use datetime('now', '-1 month') instead of DATE_SUB(NOW(), INTERVAL 1 MONTH)
- For current date/time: Use datetime('now') or date('now')
- For date arithmetic: datetime('now', '-1 month'), datetime('now', '-7 days'), etc.
- String functions: Use SQLite functions like substr(), length(), etc.
- No INTERVAL keyword - use datetime() modifiers instead"""
        elif db_type == "PostgreSQL":
            return """Use PostgreSQL-specific functions:
- For dates: Use NOW() - INTERVAL '1 month' or CURRENT_DATE - INTERVAL '1 month'
- Use PostgreSQL date functions and operators"""
        elif db_type == "MySQL":
            return """Use MySQL-specific functions:
- For dates: Use DATE_SUB(NOW(), INTERVAL 1 MONTH)
- Use MySQL date functions"""
        else:
            return "Use standard SQL syntax"