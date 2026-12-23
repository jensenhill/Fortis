from typing import Literal

from pydantic import BaseModel, Field

SeverityLevel = Literal["Critical", "High", "Medium", "Low", "Informational"]
FrameworkName = Literal["NIST_CSF", "OWASP_TOP10", "CIS_CONTROLS", "NIST_TN_2276"]


class Finding(BaseModel):
    title: str
    severity: SeverityLevel
    description: str
    evidence: str = Field(
        description="Quoted or paraphrased evidence from the source document"
    )
    source_file: str | None = None
    framework: FrameworkName | None = None
    control_id: str | None = None
    remediation: str


class SecurityReport(BaseModel):
    title: str
    client_context: str = Field(
        description="One-paragraph summary of what was reviewed"
    )
    scope: str
    executive_summary: str
    findings: list[Finding]
    overall_risk_rating: SeverityLevel
    recommendations_summary: list[str]
    diagram: str | None = Field(
        default=None,
        description="Optional mermaid flowchart source describing the client architecture or data flow",
    )


SEVERITY_ORDER = ["Critical", "High", "Medium", "Low", "Informational"]


def severity_counts(report: SecurityReport) -> dict[str, int]:
    counts = {sev: 0 for sev in SEVERITY_ORDER}
    for finding in report.findings:
        if finding.severity in counts:
            counts[finding.severity] += 1
    return counts


def framework_counts(report: SecurityReport) -> dict[str, int]:
    counts: dict[str, int] = {}
    for finding in report.findings:
        if finding.framework:
            counts[finding.framework] = counts.get(finding.framework, 0) + 1
    return counts
