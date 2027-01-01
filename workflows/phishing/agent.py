import base64
import json
import logging
import os
import re
from dataclasses import dataclass, field
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

from engine.llama_engine import get_model
from workflows.phishing import prompts

logger = logging.getLogger(__name__)
load_dotenv()


@dataclass
class Email:
    """A class representing an email provided by the user."""

    body: str
    urls: list[str] = field(default_factory=list)
    scan_risk_score: float | None = None
    scan_risk_category: str | None = None
    phishing_indicators: list[dict] | None = None


class Agent:
    """Agent workflow containing the attributes and methods required to analyse an Email."""

    def __init__(self, emails: list[Email]):
        """Initialise the agent workflow."""
        self.role = "user"
        self.model = get_model()
        self.emails = emails

    def _send_message(self, message: str) -> str:
        """Send a message to the loaded model, returning a response."""
        response = self.model.create_chat_completion(
            messages=[{"role": self.role, "content": message}]
        )
        return response["choices"][0]["message"]["content"]

    def _extract_urls(self, email: Email) -> list[str]:
        """Checks if a URL is in the email, returning a list of URLs if present or an empty list if not."""
        # Regex pattern provided by local AI (see ai-logs/Python URL Regex Guide...)
        url_pattern = r"(https?://\S+|www\.\S+)"

        urls = re.findall(url_pattern, email.body, re.IGNORECASE)

        valid_urls = []
        # Validate ny extracted URLs
        for url in urls:
            if url.lower().startswith("www."):
                # Add protocol if missing
                url = "https://" + url

            parsed = urlparse(url)

            if parsed.netloc and parsed.scheme in ("http", "https"):
                valid_urls.append(url)

        logger.info("The following URLs were extracted: %s", str(valid_urls))
        return list(dict.fromkeys(valid_urls))  # Removes duplicate URLs

    def _scan_urls(self, email: Email) -> tuple:
        """
        Scans the Email's URLs using VirusTotal, returning the highest risk score and category.
        If the scan could not be completed, None is returned.
        """
        logger.info("Started scanning the URLs: %s", str(email.urls))

        URL_COUNT_MAXIMIM = 3
        urls_to_scan = email.urls

        # Prevent misuse of the API
        if len(urls_to_scan) > URL_COUNT_MAXIMIM:
            logger.warning(
                f"A significant number of URLs was provided. Only the first {URL_COUNT_MAXIMIM} will be scanned."
            )
            urls_to_scan = urls_to_scan[:3]

        # Check if an API key was provided
        api_key = os.getenv("VT_API_KEY")
        if api_key is None:
            logger.warning(
                "The application did not attempt to scan the URL(s) as an API key has not been provided in the .env file."
            )
            return None, None

        # Query the VirusTotal API
        results = []
        for url in urls_to_scan:
            url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")
            try:
                response = requests.get(
                    f"https://www.virustotal.com/api/v3/urls/{url_id}",
                    headers={"x-apikey": api_key},
                    timeout=15,
                )

                response.raise_for_status()

                if response.status_code == 200:
                    results.append(
                        response.json()["data"]["attributes"]["last_analysis_stats"]
                    )
                else:
                    logger.error("Failed to query VirusTotal API: %s", response.text)
            except requests.RequestException as exc:
                logger.warning("Failed to query VirusTotal API: %s", exc)
                return None, None
            except (ValueError, KeyError, TypeError) as exc:
                logger.warning("Unexpected VirusTotal response: %s", exc)
                return None, None

        # Caluclate a risk score and consider the highest
        risk_scores = []
        for result in results:
            malicious = result.get("malicious", 0)
            suspicious = result.get("suspicious", 0)
            total = sum(result.values())

            # Avoid ZeroDivisionError if VirusTotal returns no results
            if total == 0:
                continue

            # Risk = (Malicious + Suspicious)/(Malicious + Suspicious + Harmless + Undetected) * 100
            risk = ((malicious + suspicious) / total) * 100
            risk_scores.append(risk)

        scan_risk_score = None
        scan_risk_category = None
        if risk_scores:
            highest_risk = max(risk_scores)
            risk_category = "low"
            scan_risk_score = max(risk_scores)
            if highest_risk > 3:
                risk_category = "medium"
            if highest_risk > 10:
                risk_category = "high"
            scan_risk_category = risk_category

        logger.info(
            "The URLs have been successfully scanned. The highest risk score was %i and risk category %s.",
            scan_risk_score,
            scan_risk_category,
        )
        return scan_risk_score, scan_risk_category

    def _extract_phishing_indicators(self, email: Email) -> list[dict] | None:
        """Asks the model to extract phishing indicators using the NIST TN 2276 framework."""

        logger.info("Tasked the agent with extracting phishing indicators.")
        response = self._send_message(f"{prompts.INDICATOR_EXTRACTION}\n{email.body}")
        # Some models may wrap their response in markdown
        response = response.strip().removeprefix("```json").removesuffix("```").strip()

        indicators = []
        try:
            indicators = json.loads(response)
        except json.JSONDecodeError as exc:
            logger.error("Invalid JSON returned by the agent: %s", exc.msg)
            return None

        relevant_indicators = []
        for indicator in indicators:
            if indicator.get("present") is True:
                indicator.pop("present")
                relevant_indicators.append(indicator)

        logger.info("Phishing indicators were successfully extracted from the email.")
        return relevant_indicators

    def _generate_report(self, email: Email) -> str:
        """Asks the model to generate a report that communicates results to the user."""
        logger.info("Tasked the agent with generating the report.")

        # Add URLs detected in the email
        urls_detected = f"\n\nURLS DETECTED\n{', '.join(email.urls)}"

        # Add results from the URL scan (if applicable)
        scan_results = "\n\nURL SCAN RESULTS\n"
        if email.scan_risk_category is not None and email.scan_risk_score is not None:
            scan_results += f"""
Risk Score: {email.scan_risk_score}
Risk Category: {email.scan_risk_category}
Note: This is the highest risk score if multiple URLs are present.
            """
        else:
            if len(email.urls) > 0:
                scan_results += "There was an error while scanning the URL - make this clear in the report."
            else:
                scan_results += (
                    "There are no scan results since no URLs were extracted."
                )

        # Add results from the phishing indicator extraction (if applicable)
        phishing_indicators = "\n\nPHISHING INDICATORS\n"
        if email.phishing_indicators is not None:
            if len(email.phishing_indicators) > 0:
                phishing_indicators += json.dumps(email.phishing_indicators, indent=2)
            else:
                phishing_indicators += "The agent did not find any phishing indicators present in the email."
        else:
            phishing_indicators += "There was an error while extracting phishing indicators - make this clear in the report."

        # Add email
        email_body = f"\n\nEMAIL RECEIVED\n{email.body}"

        response = self._send_message(
            prompts.REPORT_GENERATION
            + urls_detected
            + scan_results
            + phishing_indicators
            + email_body
        )

        logger.info("The report was successfully generated.")
        return response

    def run(self) -> list[str]:
        """Execute the agent workflow, returning the final list of reports."""
        logger.info("Agent execution has successfully started")

        reports = []
        for email in self.emails:
            # 1. Extract any URLs
            email.urls = self._extract_urls(email)

            # 2. Scan URLs if present
            if len(email.urls) > 0:
                email.scan_risk_score, email.scan_risk_category = self._scan_urls(email)
            else:
                logger.info(
                    "No URLs were present in the email, so the scanning stage will be skipped."
                )

            # 3. Extract phishing indicators
            email.phishing_indicators = self._extract_phishing_indicators(email)

            # 4. Generate report
            report = self._generate_report(email)

            reports.append(report)

        return reports
