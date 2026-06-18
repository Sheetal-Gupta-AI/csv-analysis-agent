from src.tools import ( load_folder, generate_business_summary, join_datasets, aggregate_dataset)
from src.agent import run_agent


load_folder(
    r"C:\Sheetal\Projects\csv files"
)

print("CSV Analytics Agent")


while True:

    user_input = input("\nYou: ")

    if user_input.lower() in [
        "exit",
        "quit"
    ]:
        break

    print("\nAssistant:")
    print(
        run_agent(user_input)
    )

