import os
from pyagentspec.loader import load_agent_spec
from wayflowcore.agentspec import AgentSpecLoader
from wayflowcore.models import OpenAICompatibleModel

def run_agent_query(prompt: str, spec_path: str = "agent.yaml") -> str:
    # Load and validate spec
    spec = load_agent_spec(spec_path)
    
    # Point LiteLLM or OpenAI-compatible client to Ollama endpoint
    ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    
    llm_backend = OpenAICompatibleModel(
        model_id="llama3",
        base_url=ollama_base_url,
        api_key="ollama"  # placeholder for local execution
    )
    
    loader = AgentSpecLoader()
    agent = loader.load_component(spec)
    agent.llm = llm_backend
    
    conversation = agent.start_conversation()
    conversation.append_user_message(prompt)
    conversation.execute()
    
    return conversation.get_last_message().content