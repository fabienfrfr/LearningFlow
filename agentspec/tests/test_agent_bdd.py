import os
from pytest_bdd import scenarios, given, when, then
from agent_runner import run_agent_query

scenarios("../features/agent.feature")

@given('the agent specification file "agent.yaml"')
deftest_spec_exists(tmp_path):
    assert os.path.exists("agent.yaml"), "agent.yaml must exist in the root directory"

@when('the user asks "{prompt}"', target_fixture="agent_output")
def ask_agent(prompt):
    # Ensure Ollama is running locally with llama3
    return run_agent_query(prompt)

@then("the agent response should not be empty")
def verify_response(agent_output):
    assert agent_output is not None
    assert len(agent_output.strip()) > 0
    print(f"\n[Agent output received]: {agent_output}")