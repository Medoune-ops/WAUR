import logging
import os
from core.schema import WAURState
from core.config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, GOOGLE_API_KEY
from utils.logger import get_agent_logger, log_agent_reasoning
from tools.nmap_wrapper import run_nmap_scan
from core.scope_manager import is_in_scope
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

logger = get_agent_logger("ReconAgent")

def recon_agent_node(state: WAURState) -> WAURState:
    """
    LangGraph node for the Recon Agent.
    """
    target = state.get("target_url")
    log_agent_reasoning("Recon", f"Starting reconnaissance on {target} using Gemini Flash")
    
    # 1. Scope Check
    if not is_in_scope(target):
        state["last_message"] = f"Aborting: {target} is OUT OF SCOPE."
        state["is_finished"] = True
        return state

    # 2. Run Nmap (Simulated or Real depending on environment)
    scan_results = run_nmap_scan(target, "-F")
    
    # 3. Gemini Reasoning (Prioritize ports/services)
    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=GOOGLE_API_KEY
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are the Recon Agent of WAUR. You analyze network scan results to identify the attack surface and suggest next steps."),
        ("user", "Target: {target}\nScan Results:\n{results}")
    ])
    chain = prompt | llm
    analysis = chain.invoke({"target": target, "results": scan_results.get("raw_output")})
    
    state["recon_results"] = {
        "nmap_raw": scan_results.get("raw_output"),
        "gemini_analysis": analysis.content,
        "status": "completed"
    }
    
    log_agent_reasoning("Recon", f"Gemini Recon Analysis: {analysis.content[:500]}...")
    
    state["last_message"] = "Initial reconnaissance completed with Gemini analysis."
    state["current_agent"] = "SAST"
    
    return state
