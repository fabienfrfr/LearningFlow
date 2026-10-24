Feature: Standard MCP and Ollama Agent Execution
  As a developer
  I want my declarative agent to solve tasks using standard MCP tools
  So that the architecture remains fully decoupled and portable

  Scenario: Asking a tool-enabled agent a question
    Given the declarative agent specification file "agent.yaml"
    When the user submits a query requiring tool context
    Then the agent should execute successfully via LiteLLM and return a response