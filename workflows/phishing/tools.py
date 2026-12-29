import logging
from urllib.parse import urlparse

logger = logging.getLogger(__name__)


def scan_url(url):
    logger.info(f"LLM called scan_url() with {url!s}")

    # Validate URL
    parsed = urlparse(url)

    if not parsed.hostname or parsed.scheme not in ("http", "https"):
        return {"error": "Invalud URL"}

    # Temporary placeholder for logic
    return {"url": url, "status": "ready_to_scan"}


TOOLS = {
    "scan_url": {
        "function": scan_url,
        "description": "Scans a supplied URL",
        "requires_approval": True,
    }
}
