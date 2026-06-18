from langchain.chat_models import init_chat_model
from langchain.agents import create_agent


from src.tools import (
    list_datasets,
    profile_dataset,
    analyze_dataset,
    describe_dataset,
    discover_relationships,
    aggregate_dataset,
    generate_business_summary
)

llm = init_chat_model(
    "gpt-4o",
    model_provider="openai"
)

agent = create_agent(
    model=llm,
    tools=[
        list_datasets,
        profile_dataset,
        analyze_dataset,
        describe_dataset,
        discover_relationships,
        aggregate_dataset,
        generate_business_summary
    ],
    system_prompt="""
You are a CSV Analytics Agent.

Always use tools when answering dataset questions.
Never invent dataset contents.
Use conversation history for context.
"""
)

conversation_history = []


def run_agent(user_input: str) -> str:

    conversation_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    result = agent.invoke(
        {
            "messages": conversation_history
        }
    )
    #debug code
    for message in result["messages"]:
        if hasattr( message, "tool_calls") and message.tool_calls:
            for tool_call in message.tool_calls:
                print(
                    f"\nTOOL CALLED: "
                    f"{tool_call['name']}")
                print(
                    f"ARGS: "
                    f"{tool_call['args']}")


    response = (
        result["messages"][-1].content
    )

    conversation_history.append(
        {
            "role": "assistant",
            "content": response
        }
    )
    return response