# Critical Test Queries

## Query 1
Question:
What GMP requirements apply to aseptic filling?

Traversal:
(Regulation)-[:REQUIRES]->(Requirement)-[:APPLIES_TO]->(Process)

## Query 2
Question:
Find cross-references between MHRA and EU GMP Annex 1

Traversal:
(Regulation {authority:'MHRA'})-[:REFERENCES]->(Regulation {authority:'EMA'})
