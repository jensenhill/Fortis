import logging
import time

from core.attachments import get_latest_uploaded_file
from workflows.phishing.agent import Agent, Email

logger = logging.getLogger(__name__)


async def run_phishing_workflow(
    engagement_id: str,
    message: str,
    history: list,
) -> str:
    """
    Temporary stub workflow for the phishign enhancement.
    """
    attachment_path = get_latest_uploaded_file(engagement_id)
    if attachment_path is None:
        return (
            "An email file must have been provided in order to use the Phishing role."
        )

    email_body = attachment_path.read_text(encoding="utf-8")
    email = Email(body=email_body)

    agent = Agent(emails=[email])

    start = time.perf_counter()
    reports = agent.run()
    end = time.perf_counter()

    logger.info("Agent execution time was %.2f seconds.", end - start)
    return reports[0]
