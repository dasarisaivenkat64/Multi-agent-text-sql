"""
Validator Agent: Validates SQL syntax and safety
"""
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
import re
import json
import config

load_dotenv()


class ValidatorAgent:
    """Agent that validates SQL queries for syntax and safety"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            temperature=config.VALIDATOR_TEMPERATURE,
            api_key=config.OPENAI_API_KEY
        )
        self.allowed_tables = {
            'categories', 'products', 'customers', 'orders', 
            'order_items', 'reviews'
        }
        self.dangerous_keywords = {
            'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 
            'CREATE', 'TRUNCATE', 'EXEC', 'EXECUTE', 'GRANT', 'REVOKE'
        }
    
    def validate(self, sql_query: str) -> dict:
        """
        Validate SQL query
        
        Returns:
            dict with 'valid' (bool) and 'message' (str)
        """
        # Basic safety checks
        sql_upper = sql_query.upper().strip()
        
        # Check if it's a SELECT query
        if not sql_upper.startswith('SELECT'):
            return {
                'valid': False,
                'message': 'Only SELECT queries are allowed'
            }
        
        # Check for dangerous keywords
        for keyword in self.dangerous_keywords:
            if keyword in sql_upper:
                return {
                    'valid': False,
                    'message': f'Dangerous keyword "{keyword}" is not allowed'
                }
        
        # Check for SQL injection patterns
        injection_patterns = [
            r';\s*(DROP|DELETE|UPDATE|INSERT)',
            r'UNION\s+SELECT',
            r'--',
            r'/\*',
            r'EXEC\s*\(',
            r'xp_',
        ]
        
        for pattern in injection_patterns:
            if re.search(pattern, sql_upper, re.IGNORECASE):
                return {
                    'valid': False,
                    'message': 'Potential SQL injection detected'
                }
        
        # Use LLM for syntax validation
        try:
            prompt = ChatPromptTemplate.from_messages([
                ("system", """You are a SQL validator. Check if the SQL query is syntactically correct and safe.

Rules:
1. Must be a SELECT query only
2. Must use valid SQL syntax
3. Must reference only allowed tables: categories, products, customers, orders, order_items, reviews
4. No dangerous operations

Respond with JSON:
{{
    "valid": true/false,
    "message": "explanation",
    "suggestions": ["suggestion1", "suggestion2"]
}}"""),
                ("human", "Validate this SQL query:\n{sql}")
            ])
            
            messages = prompt.format_messages(sql=sql_query)
            response = self.llm.invoke(messages)
            
            # Parse response
            content = response.content if hasattr(response, 'content') else str(response)
            
            # Try to find JSON in the response
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())
            else:
                result = json.loads(content)
            
            return result
            
        except Exception as e:
            # If LLM validation fails, do basic check
            return {
                'valid': True,
                'message': 'Basic validation passed (LLM validation failed)',
                'suggestions': []
            }
