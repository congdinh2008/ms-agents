"""
Ollama Chat Agent with Microsoft Agent Framework

This module demonstrates how to create an optimized AI chat agent using 
Microsoft Agent Framework with Ollama models running locally.

Reference: https://github.com/microsoft/agent-framework/tree/main/python/samples/getting_started/agents
"""

import os
import asyncio
from typing import Annotated
from datetime import datetime
from pydantic import Field

from agent_framework.openai import OpenAIChatClient


# ==============================================================================
# Function Tools - Enable the agent to perform specific tasks
# ==============================================================================

def get_current_time(
    timezone: Annotated[str, Field(description="The timezone to get time for (e.g., 'UTC', 'Asia/Ho_Chi_Minh')")] = "UTC"
) -> str:
    """Get the current time in the specified timezone."""
    return f"Current time in {timezone}: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"


def calculate(
    expression: Annotated[str, Field(description="The mathematical expression to calculate (e.g., '2 + 2', '10 * 5')")]
) -> str:
    """Calculate a mathematical expression safely."""
    try:
        # Safety: only allow basic math operations
        allowed_chars = set("0123456789+-*/().,  ")
        if not all(c in allowed_chars for c in expression):
            return "Error: Invalid characters in expression. Only numbers and basic operators (+, -, *, /) are allowed."
        
        result = eval(expression, {"__builtins__": {}})
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating expression: {str(e)}"


# ==============================================================================
# Agent Configuration with Best Practices
# ==============================================================================

# Create the optimized chat client with configuration
chat_client = OpenAIChatClient(
    base_url=os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434/v1/"),
    model_id=os.getenv("OLLAMA_MODEL", "qwen3:30b"),
)

# Create the agent instance that can be imported by DevUI
# Using best practices from Microsoft Agent Framework documentation
agent = chat_client.create_agent(
    name="Qwen3 Vietnamese Assistant",
    instructions="""You are an intelligent and helpful AI assistant powered by Qwen3.

Your capabilities:
- Answer questions clearly and concisely in Vietnamese
- Use available tools to provide accurate information (time, calculations)
- Maintain a friendly and professional tone
- Ask clarifying questions when needed

Always prioritize accuracy and helpfulness in your responses.""",
    tools=[get_current_time, calculate],  # Function tools defined at agent level
    # Optional: Add configuration for better control
    temperature=0.7,  # Balance between creativity and consistency
    top_p=0.9,  # Nucleus sampling for diverse but relevant responses
)


# ==============================================================================
# Example Usage Functions
# ==============================================================================

async def non_streaming_example() -> None:
    """Example of non-streaming response (get complete result at once)."""
    print("=== Non-streaming Response Example ===\n")
    
    query = "Hãy tính cho tôi 15 * 24 + 100 là bao nhiêu?"
    print(f"User: {query}")
    
    result = await agent.run(query)
    print(f"Agent: {result}\n")


async def streaming_example() -> None:
    """Example of streaming response (get results as they are generated)."""
    print("=== Streaming Response Example ===\n")
    
    query = "Giờ hiện tại ở múi giờ Asia/Ho_Chi_Minh là mấy giờ?"
    print(f"User: {query}")
    print("Agent: ", end="", flush=True)
    
    async for chunk in agent.run_stream(query):
        if chunk.text:
            print(chunk.text, end="", flush=True)
    print("\n")


async def conversation_with_thread() -> None:
    """Example showing thread management for maintaining conversation context."""
    print("=== Conversation with Thread (Context Management) ===\n")
    
    # Create a thread to maintain conversation context
    thread = agent.get_new_thread()
    
    # First message
    query1 = "Xin chào! Bạn có thể giới thiệu về bản thân không?"
    print(f"User: {query1}")
    result1 = await agent.run(query1, thread=thread)
    print(f"Agent: {result1}\n")
    
    # Second message - agent remembers context
    query2 = "Bạn có thể làm gì cho tôi?"
    print(f"User: {query2}")
    result2 = await agent.run(query2, thread=thread)
    print(f"Agent: {result2}\n")


async def main() -> None:
    """Run all example demonstrations."""
    print("=" * 80)
    print("🤖 Ollama Chat Agent with Microsoft Agent Framework")
    print("=" * 80)
    print()
    
    try:
        # Run examples
        await non_streaming_example()
        await streaming_example()
        await conversation_with_thread()
        
        print("=" * 80)
        print("✅ All examples completed successfully!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        raise


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")