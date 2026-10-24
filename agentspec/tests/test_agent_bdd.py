import os
from pytest_bdd import scenarios, given, when, then
from agent_runner import run_agent_query

scenarios("../features/agent.feature")

@given('the declarative agent specification file "agent.yaml"')
def verify_spec_exists():
    assert os.path.exists("agent.yaml"), "agent.yaml must exist"

@when('the user submits a query requiring tool context', target_fixture="agent_output")
def submit_query():
    # Example query leveraging the ReAct loop
    return run_agent_query("List available files using your tools or summarize the current directory status.")

@then("the agent should execute successfully via LiteLLM and return a response")
def verify_result(agent_output):
    assert agent_output is not None
    assert len(agent_output.strip()) > 0
    print(f"\n[MCP Agent Response]: {agent_output}")