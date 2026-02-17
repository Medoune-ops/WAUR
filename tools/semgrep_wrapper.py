import subprocess
import json
import logging
import os

logger = logging.getLogger("SemgrepWrapper")

def run_semgrep_scan(target_path: str) -> dict:
    """
    Runs Semgrep on a local directory and returns results as dict.
    """
    logger.info(f"Running Semgrep on {target_path}")
    if not os.path.exists(target_path):
        return {"error": "Path does not exist"}
        
    try:
        cmd = ["semgrep", "scan", "--json", "--config", "auto", target_path]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return json.loads(result.stdout)
    except Exception as e:
        logger.error(f"Semgrep failed: {e}")
        return {"error": str(e)}
