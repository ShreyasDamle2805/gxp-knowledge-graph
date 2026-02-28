# Chatbot Architecture

1. User inputs a regulatory question
2. LLM converts the question into a Cypher query
3. Neo4j executes graph traversal
4. Results are returned with citation paths

Neo4j is the source of truth.
The LLM is used only for intent-to-query translation.
