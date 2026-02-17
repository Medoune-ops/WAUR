import sys
from typing import TypedDict
from langgraph.graph import StateGraph, END
from core.schema import WAURState
from agents.recon_agent import recon_agent_node
# from agents.sast_agent import sast_agent_node
# from agents.dast_agent import dast_agent_node
from agents.judge_agent import judge_agent_node
from agents.rapporteur_agent import rapporteur_agent_node
from utils.logger import setup_logging, console

# Setup pretty logging
setup_logging()

def create_waur_graph():
    workflow = StateGraph(WAURState)

    # 1. Define Nodes
    workflow.add_node("Recon", recon_agent_node)
    # workflow.add_node("SAST", sast_agent_node)
    # workflow.add_node("DAST", dast_agent_node)
    workflow.add_node("Judge", judge_agent_node)
    workflow.add_node("Rapporteur", rapporteur_agent_node)

    # 2. Define Edges (Simplification: sequential for now)
    workflow.set_entry_point("Recon")
    workflow.add_edge("Recon", "Judge") # Simplified path for demo
    workflow.add_edge("Judge", "Rapporteur")
    workflow.add_edge("Rapporteur", END)

    return workflow.compile()

def main():
    console.print("[bold blue]--- Welcome to WAUR (Multi-Agent Security Auditor) ---[/bold blue]")
    target = input("Enter target URL or IP (e.g., localhost): ")
    if not target:
        target = "localhost"

    # Initial state
    initial_state: WAURState = {
        "target_url": target,
        "current_agent": "Recon",
        "findings": [],
        "recon_results": {},
        "sast_results": [],
        "dast_results": [],
        "is_finished": False,
        "report_path": None,
        "last_message": "Starting audit workflow..."
    }

    graph = create_waur_graph()
    
    try:
        console.print(f"[green]Launching multi-agent audit on {target}...[/green]")
        for output in graph.stream(initial_state):
            for key, value in output.items():
                console.print(f"\n[bold yellow]Agent [{key}] Update:[/bold yellow]")
                console.print(f"Message: {value.get('last_message')}")
        
        console.print("\n[bold green]--- Audit Complete ---[/bold green]")
    except Exception as e:
        console.print(f"[bold red]Critical error: {e}[/bold red]")
        sys.exit(1)

if __name__ == "__main__":
    main()
