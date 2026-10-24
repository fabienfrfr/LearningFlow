import os
from pyagentspec.loader import load_agent_spec
from wayflowcore.agentspec import AgentSpecLoader
from wayflowcore.models import OpenAICompatibleModel
from wayflowcore.mcp import enable_mcp_without_auth

def run_agent_query(prompt: str, spec_path: str = "agent.yaml") -> str:
    # 1. Load declarative spec
    spec = load_agent_spec(spec_path)
    
    # 2. Setup LiteLLM / Ollama connection parameters
    ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    
    llm_backend = OpenAICompatibleModel(
        model_id="llama3",
        base_url=ollama_base_url,
        api_key="ollama"
    )
    
    # 3. Enable standard MCP handling in WayFlow runtime
    enable_mcp_without_auth()
    
    loader = AgentSpecLoader()
    agent = loader.load_component(spec)
    agent.llm = llm_backend
    
    # 4. Execute conversation loop (ReAct + MCP)
    conversation = agent.start_conversation()
    conversation.append_user_message(prompt)
    conversation.execute()
    
    return conversation.get_last_message().content