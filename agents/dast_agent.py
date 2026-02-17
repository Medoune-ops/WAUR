from core.schema import WAURState, Finding
from core.config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, GOOGLE_API_KEY
from utils.logger import get_agent_logger, log_agent_reasoning
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import uuid

logger = get_agent_logger("DASTAgent")

def dast_agent_node(state: WAURState) -> WAURState:
    """
    LangGraph node for the DAST Agent.
    """
    target = state.get("target_url")
    log_agent_reasoning("DAST", f"Starting Dynamic Analysis on {target}")
    
    # Simulate ZAP results for the demo
    alerts = [{"name": "Missing Security Headers", "risk": "Medium", "url": target}]
    
    # Gemini Reasoning over dynamic findings
    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=GOOGLE_API_KEY
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are the DAST Agent of WAUR. You analyze dynamic scan alerts."),
        ("user", "Alerts:\n{alerts}")
    ])
    chain = prompt | llm
    analysis = chain.invoke({"alerts": str(alerts)})
    
    if alerts:
        for a in alerts:
            finding = Finding(
                agent="DAST",
                type="dynamic_vuln",
                severity=a["risk"].lower(),
                description=a["name"],
                evidence=a["url"],
                confirmed=False
            )
            state["findings"].append(finding)
            
    log_agent_reasoning("DAST", f"Gemini DAST Analysis: {analysis.content[:500]}...")
    state["last_message"] = f"DAST analysis complete with Gemini review. Total findings: {len(state['findings'])}"
    state["current_agent"] = "Judge"
    
    return state
