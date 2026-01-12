import asyncio
import os
from dotenv import load_dotenv

# 1. Use Groq (Supports Tool Calling natively)
from langchain_groq import ChatGroq

# Your local MCP imports
from mcp_use import MCPAgent, MCPClient

async def run_memory_chat():
    """Run a chat using MCPAgent with Llama 3.1 via Groq."""
    
    load_dotenv()
    
    # Check for API Key
    if not os.getenv("GROQ_API_KEY"):
        print("❌ Error: GROQ_API_KEY not found in .env file.")
        print("   Get a free key here: https://console.groq.com/keys")
        return

    # Config file path
    config_file = "mcpServer/weather.json"

    print("Initializing chat with Llama-3.1-70b (via Groq)...")

    # Create MCP client
    client = MCPClient.from_config_file(config_file)

    # 2. Configure Groq LLM
    # Groq supports the 'tools' parameter that MCPAgent needs.
    llm = ChatGroq(
        model="llama-3.1-8b-instant", # Or "llama-3.1-8b-instant" for speed
        temperature=0,
        max_retries=2,
    )

    # Create agent with memory_enabled=True
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=15,
        memory_enabled=True,
    )

    print("\n===== Interactive MCP Chat (Groq) =====")
    print("Type 'exit' or 'quit' to end the conversation")
    print("Type 'clear' to clear conversation history")
    print("=======================================\n")

    try:
        while True:
            user_input = input("\nYou: ")

            if user_input.lower() in ["exit", "quit"]:
                break

            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared.")
                continue

            print("\nAssistant: ", end="", flush=True)

            try:
                response = await agent.run(user_input)
                print(response)

            except Exception as e:
                print(f"\nError: {e}")

    finally:
        if client and client.sessions:
            await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(run_memory_chat())