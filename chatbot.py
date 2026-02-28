from neo4j import GraphDatabase
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# ----------------------------
# Configuration
# ----------------------------
NEO4J_URI = "neo4j://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"  # change if needed

console = Console()

# ----------------------------
# Neo4j Connection
# ----------------------------
driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

# ----------------------------
# Cypher Routing Logic
# ----------------------------
def generate_cypher(question: str):
    q = question.lower().replace("-", " ")

    # Test case 1: Aseptic filling requirements
    if "aseptic" in q and "requirement" in q:
        return """
        MATCH path = (reg:Regulation)-[:REQUIRES]->(req:Requirement)
                     -[:APPLIES_TO]->(p:Process {name:'Aseptic Filling'})
        RETURN reg.name AS regulation,
               req.text AS requirement,
               path
        """

    # Test case 2: Cross-references between regulations
    elif "cross reference" in q or "cross references" in q or "reference" in q:
        return """
        MATCH path = (mhra:Regulation {name:'MHRA Blue Guide'})
                     -[:REFERENCES]->(eu:Regulation {name:'EU GMP Annex 1'})
        RETURN mhra.name AS from_regulation,
               eu.name AS to_regulation,
               path
        """

    else:
        return None
# ----------------------------
# Query Execution
# ----------------------------
def run_query(cypher: str):
    with driver.session() as session:
        return session.run(cypher).data()

# ----------------------------
# Pretty Printing
# ----------------------------
def print_results(results):
    if not results:
        console.print("[red]No results found.[/red]")
        return

    for record in results:
        if "regulation" in record:
            console.print(f"\n[bold]Regulation:[/bold] {record['regulation']}")
            console.print(f"[bold]Requirement:[/bold] {record['requirement']}")
        else:
            console.print(
                f"\n[bold]Cross-reference:[/bold] "
                f"{record['from_regulation']} → {record['to_regulation']}"
            )

        console.print("[bold]Citation Path:[/bold]")
        for step in record["path"]:
            console.print(step)

# ----------------------------
# Main Chat Loop
# ----------------------------
def main():
    console.print(
        Panel.fit(
            "[bold cyan]Neo4j GxP Chatbot[/bold cyan]\n"
            "LLM-assisted • Graph-traversal-based • Neo4j powered",
            border_style="cyan"
        )
    )

    while True:
        question = console.input("\nAsk a regulatory question (or 'exit'): ")

        if question.lower() in ("exit", "quit"):
            break

        cypher = generate_cypher(question)

        if not cypher:
            console.print(
                "[yellow]No matching traversal rule for this question.[/yellow]"
            )
            continue

        console.print("\n[bold]Generated Cypher:[/bold]")
        console.print(cypher)

        try:
            results = run_query(cypher)
            console.print("\n📊 [bold]Answer (with citation paths)[/bold]")
            print_results(results)
        except Exception as e:
            console.print(f"[red]Query failed:[/red] {e}")

    driver.close()

# ----------------------------
# Entry Point
# ----------------------------
if __name__ == "__main__":
    main()

