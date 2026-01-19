"""
Orchestrator: Coordinates multi-agent system
"""
from agents.planner_agent import PlannerAgent
from agents.sql_generator_agent import SQLGeneratorAgent
from agents.validator_agent import ValidatorAgent
from agents.executor_agent import ExecutorAgent
from agents.response_formatter_agent import ResponseFormatterAgent
from core.database_manager import DatabaseManager
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Orchestrator:
    """Orchestrates the multi-agent system for Text2SQL"""
    
    def __init__(self):
        self.db_manager = DatabaseManager()
        self.planner = PlannerAgent()
        self.sql_generator = SQLGeneratorAgent()
        self.validator = ValidatorAgent()
        self.executor = ExecutorAgent(self.db_manager)
        self.formatter = ResponseFormatterAgent()
    
    def process_query(self, user_query: str) -> dict:
        """
        Process user query through the multi-agent pipeline
        
        Returns:
            dict with response, sql_query, and metadata
        """
        logger.info(f"Processing query: {user_query}")
        
        try:
            # Step 1: Get schema information
            schema_info = self.db_manager.get_schema_info()
            
            # Step 2: Plan the query
            logger.info("Step 1: Planning query...")
            query_plan = self.planner.plan_query(user_query, schema_info)
            logger.info(f"Query plan: {query_plan}")
            
            # Step 3: Generate SQL
            logger.info("Step 2: Generating SQL...")
            sql_query = self.sql_generator.generate_sql(query_plan, schema_info)
            logger.info(f"Generated SQL: {sql_query}")
            
            # Step 4: Validate SQL
            logger.info("Step 3: Validating SQL...")
            validation = self.validator.validate(sql_query)
            if not validation['valid']:
                return {
                    'success': False,
                    'response': f"Query validation failed: {validation['message']}",
                    'sql_query': sql_query,
                    'error': validation['message']
                }
            logger.info("SQL validation passed")
            
            # Step 5: Execute SQL
            logger.info("Step 4: Executing SQL...")
            query_result = self.executor.execute(sql_query)
            if not query_result['success']:
                return {
                    'success': False,
                    'response': f"Query execution failed: {query_result['error']}",
                    'sql_query': sql_query,
                    'error': query_result['error']
                }
            logger.info(f"Query executed: {query_result['row_count']} rows returned")
            
            # Step 6: Format response
            logger.info("Step 5: Formatting response...")
            formatted_response = self.formatter.format_response(
                user_query, query_result, sql_query
            )
            
            return {
                'success': True,
                'response': formatted_response,
                'sql_query': sql_query,
                'row_count': query_result['row_count'],
                'data': query_result['data']
            }
            
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            return {
                'success': False,
                'response': f"An error occurred: {str(e)}",
                'sql_query': None,
                'error': str(e)
            }
    
    def close(self):
        """Close database connections"""
        self.db_manager.close()
