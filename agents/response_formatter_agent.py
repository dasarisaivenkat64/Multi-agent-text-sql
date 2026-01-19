"""
Response Formatter Agent: Formats query results in natural language
"""
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
import json
import config

load_dotenv()


class ResponseFormatterAgent:
    """Agent that formats SQL results into natural language responses"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            temperature=config.FORMATTER_TEMPERATURE,
            api_key=config.OPENAI_API_KEY
        )
    
    def format_response(self, user_query: str, query_result: dict, sql_query: str = None) -> str:
        """
        Format query results into natural language response
        
        Args:
            user_query: Original user query
            query_result: Result from ExecutorAgent
            sql_query: The SQL query that was executed (optional)
            
        Returns:
            Formatted natural language response
        """
        if not query_result['success']:
            return f"I encountered an error while processing your query: {query_result['error']}"
        
        data = query_result['data']
        row_count = query_result['row_count']
        
        if row_count == 0:
            return "I found no results matching your query."
        
        # Format data for LLM
        data_str = json.dumps(data[:50], indent=2)  # Limit to first 50 rows
        if row_count > 50:
            data_str += f"\n... and {row_count - 50} more rows"
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful assistant that explains database query results in natural language.

User asked: {query}

Query Results ({count} rows):
{data}

Your task:
1. Summarize the results in a clear, natural way
2. Highlight key findings or interesting patterns
3. If there are many results, provide a summary and mention the total count
4. Be conversational and helpful
5. Don't just list all the data - provide insights

Keep the response concise but informative."""),
            ("human", "Format the response:")
        ])
        
        try:
            messages = prompt.format_messages(
                query=user_query,
                count=row_count,
                data=data_str
            )
            response = self.llm.invoke(messages)
            content = response.content if hasattr(response, 'content') else str(response)
            return content
        except Exception as e:
            # Fallback to simple formatting
            return self._simple_format(data, row_count)
    
    def _simple_format(self, data: list, row_count: int) -> str:
        """Simple fallback formatting"""
        if row_count == 0:
            return "No results found."
        
        response = f"Found {row_count} result(s):\n\n"
        
        # Show first few rows
        for i, row in enumerate(data[:10], 1):
            response += f"{i}. {row}\n"
        
        if row_count > 10:
            response += f"\n... and {row_count - 10} more results"
        
        return response
