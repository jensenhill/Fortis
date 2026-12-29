from workflows.phishing.workflow import run_phishing_workflow


class SpecialistRoles:
    PHISHING = "phishing"


async def dispatch_workflow(
    role: str, engagement_id: str, message: str, history: list | None = None
) -> str | None:
    """
    Dispatch the request to the appropriate specialist, non-default workflow.
    Returns None if the role should use the original Fortis pipeline.
    """

    if role == SpecialistRoles.PHISHING:
        return await run_phishing_workflow(
            engagement_id=engagement_id,
            message=message,
            history=history or [],
        )
    else:
        return None
