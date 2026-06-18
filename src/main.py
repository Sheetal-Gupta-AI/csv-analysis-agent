from src.tools import ( load_folder, generate_business_summary, join_datasets, aggregate_dataset)
from src.agent import run_agent
from src.observability.logger import (get_logger)

logger = get_logger(__name__)

load_folder( r"C:\Sheetal\Projects\csv files")

logger.info("CSV Analytics Agent Started")
print("CSV Analytics Agent")


while True:

    user_input = input("\nYou: ")

    if user_input.lower() in [
        "exit",
        "quit"
    ]:
        break

    print("\nAssistant:")
    print( run_agent(user_input))

logger.info("CSV Analytics Agent Stopped")
