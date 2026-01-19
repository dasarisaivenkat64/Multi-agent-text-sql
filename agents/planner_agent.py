"""
Planner Agent: Understands user intent and creates query plans
"""
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
import config

load_dotenv()


class PlannerAgent:
    """Agent that plans the SQL query based on user intent"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            temperature=config.PLANNER_TEMPERATURE,
            api_key=config.OPENAI_API_KEY
        )
    
    def plan_query(self, user_query: str, schema_info: dict) -> dict:
        """
        Analyze user query and create a query plan
        
        Returns:
            dict with intent, tables_needed, filters, aggregations, etc.
        """
        schema_str = self._format_schema(schema_info)
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a SQL query planner. Analyze the user's natural language query and create a structured plan.

Available tables and columns:
{schema}

Your task:
1. Identify the user's intent (what information they want)
2. Determine which tables are needed
3. Identify any filters/conditions
4. Identify any aggregations (COUNT, SUM, AVG, etc.)
5. Identify sorting requirements
6. Identify any joins needed

Respond in JSON format with:
{{
    "intent": "description of what user wants",
    "tables": ["table1", "table2"],
    "columns_needed": ["column1", "column2"],
    "filters": [{{"column": "column_name", "operator": "=", "value": "value"}}],
    "aggregations": [{{"function": "COUNT", "column": "column_name"}}],
    "sorting": {{"column": "column_name", "direction": "DESC"}},
    "joins": [{{"type": "INNER", "table1": "table1", "table2": "table2", "on": "table1.id = table2.table1_id"}}]
}}"""),
            ("human", "{query}")
        ])
        
        try:
            messages = prompt.format_messages(schema=schema_str, query=user_query)
            response = self.llm.invoke(messages)
            
            # Parse JSON response
            import json
            import re
            
            # Extract JSON from response
            content = response.content if hasattr(response, 'content') else str(response)
            
            # Try to find JSON in the response
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                plan = json.loads(json_match.group())
            else:
                plan = json.loads(content)
            
            return plan
        except Exception as e:
            # Fallback plan
            import logging
            logging.warning(f"Planner agent error: {str(e)}")
            return {
                "intent": user_query,
                "tables": [],
                "columns_needed": [],
                "filters": [],
                "aggregations": [],
                "sorting": None,
                "joins": []
            }
    
    def _format_schema(self, schema_info: dict) -> str:
        """Format schema information as string"""
        schema_str = ""
        for table, columns in schema_info.items():
            schema_str += f"\n{table}: {', '.join(columns)}"
        return schema_str
