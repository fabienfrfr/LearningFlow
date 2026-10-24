import chainlit as cl
from agent_runner import run_agent_query  # Importing the runner function we built earlier

@cl.on_chat_start
async def start_chat():
    """Initializes the chat session when a user opens the web interface."""
    await cl.Message(
        content="🚀 **Ollama Agent Initialized** via Open Agent Spec & LiteLLM.\n\nAsk me anything!"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """Handles incoming user messages and triggers the declarative agent."""
    
    # Create a placeholder message for streaming or processing status
    msg = cl.Message(content="")
    await msg.send()

    try:
        # Call your agent execution pipeline
        response_content = run_agent_query(prompt=message.content)
        
        # Update the UI message with the agent's output
        msg.content = response_content
        await msg.update()
        
    except Exception as e:
        msg.content = f"❌ Error executing agent: {str(e)}"
        await msg.update()