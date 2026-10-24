Feature: Local Ollama Agent Execution
  As a developer
  I want to query my declarative agent specification
  So that it replies accurately using local Ollama via LiteLLM

  Scenario: Asking a simple question to the agent
    Given the agent specification file "agent.yaml"
    When the user asks "Say hello in exactly one word"
    Then the agent response should not be empty