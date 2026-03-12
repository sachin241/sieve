import re
from datetime import datetime
from typing import Dict, Optional


DATE_PATTERNS = [
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
    "%d/%m/%y",
    "%d %b %Y",
    "%d %B %Y",
    "%b %d, %Y",
    "%B %d, %Y",
]


def _parse_date(text: str) -> Optional[datetime.date]:
    text = text.strip().replace("by", "").strip()
    for fmt in DATE_PATTERNS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def parse_opportunity_message(message: str) -> Dict[str, Optional[str]]:
    """
    Very simple regex-based extraction. Works best with labeled messages.
    """
    data: Dict[str, Optional[str]] = {
        "company": None,
        "role": None,
        "eligibility": None,
        "deadline": None,
        "link": None,
    }

    normalized = message.strip()
    if not normalized:
        return data

    link_match = re.search(r"(https?://[^\s)]+)", normalized, re.IGNORECASE)
    if link_match:
        data["link"] = link_match.group(1).rstrip(".,")

    label_patterns = {
        "company": r"(?:Company|Organization|Org)\s*[:\-]\s*(.+)",
        "role": r"(?:Role|Position|Internship|Job)\s*[:\-]\s*(.+)",
        "eligibility": r"(?:Eligibility|Eligible)\s*[:\-]\s*(.+)",
        "deadline": r"(?:Deadline|Last date|Apply by)\s*[:\-]\s*(.+)",
    }

    for key, pattern in label_patterns.items():
        match = re.search(pattern, normalized, re.IGNORECASE)
        if match:
            value = match.group(1).splitlines()[0].strip()
            data[key] = value

    if data["deadline"]:
        parsed_date = _parse_date(data["deadline"])
        data["deadline"] = parsed_date

    if not data["role"]:
        role_match = re.search(r"role\s+of\s+(.+?)(?: at|$)", normalized, re.IGNORECASE)
        if role_match:
            data["role"] = role_match.group(1).strip()

    if not data["company"]:
        company_match = re.search(r"at\s+([A-Z][\w&.\- ]+)", normalized)
        if company_match:
            data["company"] = company_match.group(1).strip()

    if not data["deadline"]:
        date_match = re.search(
            r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4})",
            normalized,
        )
        if date_match:
            parsed_date = _parse_date(date_match.group(1))
            data["deadline"] = parsed_date

    return data
