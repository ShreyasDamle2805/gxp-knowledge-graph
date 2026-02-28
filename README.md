# GxP Regulatory Knowledge Graph Chatbot

A Neo4j-powered, LLM-assisted chatbot for querying GxP (GMP/GDP/GLP) regulatory requirements
using graph traversal instead of flat text search.

---

## Architecture Overview

- Neo4j 5 graph database (source of truth)
- Python chatbot using Neo4j Bolt driver
- LLM used only to translate user intent into Cypher
- Full citation paths returned for auditability

---

## Graph Model

Nodes:
- Regulation
- Requirement
- Process
- Definition
- Exemption

Relationships:
- REQUIRES
- APPLIES_TO
- REFERENCES
- DEFINES
- SUPERSEDES
- EXEMPTS

See `schema.md` for details.

---

## Setup Instructions

### 1. Start Neo4j

```bash
docker run -d \
  --name neo4j \
  -p 7474:7474 \
  -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  -v neo4j_data:/data \
  neo4j:5
