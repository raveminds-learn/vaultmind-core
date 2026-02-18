"""
Coordinator Agent

Receives every user query, classifies intent, routes to the
appropriate specialist agent, and returns the final response.
Phase 1: routes to Budget Agent only.
"""

from agents.budget_agent import BudgetAgent

budget_agent = BudgetAgent()

def handle_query(query: str, conversation_history: list) -> str:
    # Phase 1 - all queries go to Budget Agent
    # Phase 2+ - add intent classification and multi-agent routing
    return budget_agent.run(query, conversation_history)
