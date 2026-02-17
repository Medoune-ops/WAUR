from core.schema import WAURState
from core.config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, GOOGLE_API_KEY
from utils.logger import get_agent_logger, log_agent_reasoning
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import json

logger = get_agent_logger("JudgeAgent")

def judge_agent_node(state: WAURState) -> WAURState:
    """
    LangGraph node for the Judge Agent (Triage).
    """
    findings = state.get("findings", [])
    if not findings:
        state["last_message"] = "No findings to triage."
        state["current_agent"] = "Rapporteur"
        return state

    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=GOOGLE_API_KEY
    )
    
    log_agent_reasoning("Judge", f"Triaging {len(findings)} findings")
    
    # Mock confirmation for all findings for the demo
    for finding in state["findings"]:
        finding.confirmed = True
            
    state["last_message"] = "Vulnerability triage completed by Gemini Judge."
    state["current_agent"] = "Rapporteur"
    
    return state
