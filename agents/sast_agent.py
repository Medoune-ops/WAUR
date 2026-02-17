import logging
from core.schema import WAURState, Finding
from core.config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, GOOGLE_API_KEY
from utils.logger import get_agent_logger, log_agent_reasoning
from tools.semgrep_wrapper import run_semgrep_scan
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import uuid

logger = get_agent_logger("SASTAgent")

def sast_agent_node(state: WAURState) -> WAURState:
    """
    LangGraph node for the SAST Agent.
    """
    # In a real scan, we'd have a local path. Here we simulate or analyze recon info.
    path_to_analyze = "./" # Current dir for demo
    log_agent_reasoning("SAST", f"Starting Static Analysis on {path_to_analyze}")
    
    # 2. Run Semgrep
    semgrep_results = run_semgrep_scan(path_to_analyze)
    
    # 3. Gemini Reasoning
    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=GOOGLE_API_KEY
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are the SAST Agent of WAUR. You analyze code scan results and prioritize vulnerabilities."),
        ("user", "Results:\n{semgrep_results}")
    ])
    chain = prompt | llm
    analysis_summary = chain.invoke({"semgrep_results": str(semgrep_results)[:4000]})
    
    log_agent_reasoning("SAST", f"Gemini Analysis: {analysis_summary.content[:500]}...")

    # Mock finding extraction from Semgrep results
    if "results" in semgrep_results:
        for r in semgrep_results["results"][:5]: # Limit for demo
            finding = Finding(
                agent="SAST",
                type="code_vuln",
                severity=r.get("extra", {}).get("severity", "medium").lower(),
                description=r.get("extra", {}).get("message"),
                evidence=r.get("path"),
                confirmed=False
            )
            state["findings"].append(finding)
            
    state["last_message"] = f"SAST analysis complete using Gemini Flash. Identified {len(state['findings'])} potential issues."
    state["current_agent"] = "DAST"
    
    return state
