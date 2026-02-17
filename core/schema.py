import os
import uuid
from typing import TypedDict, List, Optional
from pydantic import BaseModel, Field

class Finding(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    agent: str
    type: str  # e.g., 'port', 'vuln', 'logic'
    severity: str  # 'info', 'low', 'medium', 'high', 'critical'
    description: str
    evidence: Optional[str] = None
    poc: Optional[str] = None
    confirmed: bool = False

class WAURState(TypedDict):
    target_url: str
    current_agent: str
    findings: List[Finding]
    recon_results: dict
    sast_results: List[dict]
    dast_results: List[dict]
    is_finished: bool
    report_path: Optional[str]
    last_message: str
