"""
Executor Agent: Executes SQL queries safely
"""
from core.database_manager import DatabaseManager


class ExecutorAgent:
    """Agent that executes SQL queries"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def execute(self, sql_query: str) -> dict:
        """
        Execute SQL query and return results
        
        Returns:
            dict with 'success' (bool), 'data' (list), 'error' (str)
        """
        try:
            data = self.db_manager.execute_query(sql_query)
            return {
                'success': True,
                'data': data,
                'error': None,
                'row_count': len(data)
            }
        except Exception as e:
            return {
                'success': False,
                'data': [],
                'error': str(e),
                'row_count': 0
            }
