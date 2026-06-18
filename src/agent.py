from langchain.chat_models import init_chat_model
from langchain.agents import create_agent


from src.tools import (
    list_datasets,
    profile_dataset,
    analyze_dataset,
    describe_dataset,
    discover_relationships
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
        discover_relationships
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