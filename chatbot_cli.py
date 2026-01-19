"""
CLI interface for the Text2SQL chatbot
"""
from core.orchestrator import Orchestrator
from colorama import init, Fore, Style
import sys

# Initialize colorama for Windows
init(autoreset=True)


def print_banner():
    """Print welcome banner"""
    banner = f"""
{Fore.CYAN}{'='*60}
{Fore.CYAN}  Multi-Agent Text2SQL Chatbot for E-commerce Database
{Fore.CYAN}{'='*60}
{Style.RESET_ALL}
"""
    print(banner)


def print_help():
    """Print help message"""
    help_text = f"""
{Fore.YELLOW}Available Commands:
{Style.RESET_ALL}
  - Type your question in natural language
  - Type 'help' to see this message
  - Type 'exit' or 'quit' to exit
  - Type 'schema' to see database schema

{Fore.YELLOW}Example Queries:
{Style.RESET_ALL}
  - "Show me all products in the Electronics category"
  - "What are the top 5 best-selling products?"
  - "Find customers who spent more than $1000"
  - "List all orders from last month"
  - "What's the average order value?"
  - "Show me products with low stock (less than 50)"
"""
    print(help_text)


def print_schema():
    """Print database schema"""
    schema_text = f"""
{Fore.YELLOW}Database Schema:
{Style.RESET_ALL}
{Fore.GREEN}Tables:{Style.RESET_ALL}
  - categories: id, name, description
  - products: id, name, description, price, category_id, stock_quantity, created_at
  - customers: id, name, email, phone, address, created_at
  - orders: id, customer_id, order_date, total_amount, status, shipping_address
  - order_items: id, order_id, product_id, quantity, price
  - reviews: id, product_id, customer_id, rating, comment, created_at
"""
    print(schema_text)


def main():
    """Main CLI loop"""
    print_banner()
    print_help()
    
    orchestrator = Orchestrator()
    
    try:
        while True:
            # Get user input
            print(f"\n{Fore.CYAN}You:{Style.RESET_ALL} ", end="")
            user_input = input().strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print(f"\n{Fore.YELLOW}Goodbye!{Style.RESET_ALL}")
                break
            
            if user_input.lower() == 'help':
                print_help()
                continue
            
            if user_input.lower() == 'schema':
                print_schema()
                continue
            
            # Process query
            print(f"\n{Fore.BLUE}Processing your query...{Style.RESET_ALL}\n")
            
            result = orchestrator.process_query(user_input)
            
            if result['success']:
                print(f"{Fore.GREEN}Response:{Style.RESET_ALL}")
                print(result['response'])
                
                if result.get('sql_query'):
                    print(f"\n{Fore.YELLOW}SQL Query:{Style.RESET_ALL}")
                    print(f"{Fore.WHITE}{result['sql_query']}{Style.RESET_ALL}")
                
                if result.get('row_count', 0) > 0:
                    print(f"\n{Fore.CYAN}Rows returned: {result['row_count']}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}Error:{Style.RESET_ALL} {result['response']}")
                if result.get('sql_query'):
                    print(f"\n{Fore.YELLOW}SQL Query:{Style.RESET_ALL}")
                    print(f"{Fore.WHITE}{result['sql_query']}{Style.RESET_ALL}")
    
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Interrupted. Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Fatal error: {str(e)}{Style.RESET_ALL}")
    finally:
        orchestrator.close()


if __name__ == "__main__":
    main()
