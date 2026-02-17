import os
from datetime import datetime
from core.schema import WAURState
from core.config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, GOOGLE_API_KEY
from utils.logger import get_agent_logger
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

logger = get_agent_logger("RapporteurAgent")

def rapporteur_agent_node(state: WAURState) -> WAURState:
    """
    LangGraph node for the Rapporteur Agent using Gemini Flash for professional reporting.
    """
    logger.info("Generating professional security audit report using Gemini Flash...")
    
    findings = state.get("findings", [])
    target = state.get("target_url")
    
    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=GOOGLE_API_KEY
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are the Rapporteur Agent. Create a professional markdown report summary of the security audit."),
        ("user", "Target: {target}\nFindings:\n{findings}")
    ])
    chain = prompt | llm
    report_content = chain.invoke({"target": target, "findings": str(findings)})
    
    os.makedirs("reports", exist_ok=True)
    report_filename = f"reports/audit_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(report_filename, "w", encoding="utf-8") as f:
        f.write("# WAUR Security Audit Report\n\n")
        f.write(report_content.content)
        
    state["report_path"] = report_filename
    state["last_message"] = f"Professional Gemini report generated at {report_filename}."
    state["is_finished"] = True
    
    return state
