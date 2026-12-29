import logging

logger = logging.getLogger(__name__)


async def run_phishing_workflow(
    engagement_id: str,
    message: str,
    history: list,
) -> str:
    """
    Temporary stub workflow for the phishign enhancement.
    LangChain will be introduced here later.
    """
    logger.info("Running run_phishing_workflow.")

    return (
        f"Specialist workflow activated.\n\n"
        f"Engagement: {engagement_id}\n\n"
        f"Request: {message}\n\n"
    )
