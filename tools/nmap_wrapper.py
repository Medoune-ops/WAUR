import subprocess
import json
import logging

logger = logging.getLogger("NmapWrapper")

def run_nmap_scan(target: str, args: str = "-F") -> dict:
    """
    Runs an Nmap scan and returns the JSON-parsed output or raw text.
    """
    logger.info(f"Running Nmap on {target} with args {args}")
    try:
        # Simplification: we run command and capture output
        cmd = ["nmap", target] + args.split()
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return {
            "raw_output": result.stdout,
            "error": result.stderr if result.returncode != 0 else None
        }
    except Exception as e:
        logger.error(f"Nmap scan failed: {e}")
        return {"error": str(e)}
