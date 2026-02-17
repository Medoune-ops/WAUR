from core.config import AUTHORIZED_DOMAINS
from urllib.parse import urlparse
import logging

logger = logging.getLogger("ScopeManager")

def is_in_scope(target: str) -> bool:
    """
    Checks if the target is within the authorized scope defined in AUTHORIZED_DOMAINS.
    """
    try:
        # Normalize target
        if not target.startswith(("http://", "https://")):
            hostname = target.split(":")[0]
        else:
            hostname = urlparse(target).hostname
            
        if hostname in AUTHORIZED_DOMAINS:
            logger.info(f"Target {hostname} is IN SCOPE.")
            return True
        
        logger.warning(f"Target {hostname} is OUT OF SCOPE. Authorized: {AUTHORIZED_DOMAINS}")
        return False
    except Exception as e:
        logger.error(f"Scope check failed: {e}")
        return False
