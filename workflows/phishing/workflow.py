import logging
import time
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from mailbox import mbox
from pathlib import Path

from core.attachments import get_latest_uploaded_file
from workflows.phishing.agent import Agent, Email

logger = logging.getLogger(__name__)


def _extract_text(email: EmailMessage) -> str:
    """Extracts all available text from an EmailMessage, returning it as a string."""
    if email.is_multipart():
        parts = []
        for part in email.walk():
            if part.get_content_type() == "text/plain" and not part.is_multipart():
                parts.append(part.get_content())
        return "\n".join(parts)

    if email.get_content_type() == "text/plain":
        return email.get_content()

    return ""


def _eml_to_txt(filepath: Path) -> str:
    """Converts a single .eml file to a readable string. An .eml file stores one email."""
    with filepath.open("rb") as file:
        email = BytesParser(policy=policy.default).parse(file)
    logger.info("Converted the .eml file at %s", filepath)
    return _extract_text(email)


def _mbox_to_txt(filepath: Path) -> list[str]:
    """Converts a single .box file to multiple readable strings. The .mbox file can store multiple emails."""
    emails = mbox(
        filepath, factory=lambda f: BytesParser(policy=policy.default).parse(f)
    )
    try:
        return [_extract_text(email) for email in emails]
    finally:
        logger.info("Converted the .mbox file at %s", filepath)
        emails.close()


async def run_phishing_workflow(
    engagement_id: str,
    message: str,
    history: list,
) -> str:
    """Called by the dispatcher, this function prepares the file attachment and executes the phishing agent."""

    # Fetch last attached file for analysis
    attachment_path = get_latest_uploaded_file(engagement_id)
    if attachment_path is None:
        return "An email file must have been provided in order to use the Phishing role. Please try a `.txt`, `.eml`, or `.mbox` file."

    # Attempt to extract text from the file
    files = []
    if attachment_path.suffix.lower().lstrip(".") == "eml":
        # Convert .eml file to a string
        files.append(_eml_to_txt(attachment_path))
    elif attachment_path.suffix.lower().lstrip(".") == "mbox":
        # Convert .mbox file to a list of strings
        files = _mbox_to_txt(attachment_path)
    elif attachment_path.suffix.lower().lstrip(".") == "txt":
        # Convert .txt file to a string
        files.append(attachment_path.read_text(encoding="utf-8"))

    # Validate at least one email was provided
    emails = []
    if len(files) == 0:
        return f"The file type of `{attachment_path}` is not compatible with the Phishing role. Please try a `.txt`, `.eml`, or `.mbox` file."
    else:
        for email in files:
            emails.append(Email(body=email))

    agent = Agent(emails=emails)

    start = time.perf_counter()
    reports = agent.run()
    end = time.perf_counter()

    logger.info("Agent execution time was %.2f seconds.", end - start)

    # Format the agent's response(s)
    if len(reports) == 1:
        return reports[0]
    elif len(reports) > 1:
        return "\n\n".join(
            f"# Email {i}\n{report}" for i, report in enumerate(reports, start=1)
        )
    else:
        return "Fortis encountered an issue while generating a response."
