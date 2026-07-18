import re
from typing import Dict


class MaskingService:
    def __init__(self):
        self.patterns: Dict[str, str] = {
            # ==========================
            # Personal Information
            # ==========================
            "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            # US Phone: 123-456-7890
            "PHONE_US": r"\b\d{3}-\d{3}-\d{4}\b",
            # International Phone
            "PHONE_INTL": (
                r"\+?\d{1,3}[-.\s]?" r"\(?\d{1,4}\)?[-.\s]?" r"\d{3,4}[-.\s]?\d{4}"
            ),
            # Date of Birth
            "DOB": (
                r"\b(?:0?[1-9]|[12][0-9]|3[01])[-/]"
                r"(?:0?[1-9]|1[0-2])[-/]"
                r"(?:19|20)\d{2}\b"
            ),
            # ==========================
            # Government IDs
            # ==========================
            # US SSN
            "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
            # Indian PAN
            "PAN": r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
            # Aadhaar
            "AADHAAR": r"\b\d{4}\s?\d{4}\s?\d{4}\b",
            # Passport (India)
            "PASSPORT": r"\b[A-PR-WYa-pr-wy][1-9]\d{6}\b",
            # Driving License (India)
            "DRIVING_LICENSE": r"\b[A-Z]{2}\d{2}\s?\d{11}\b",
            # GSTIN
            "GSTIN": (r"\b\d{2}[A-Z]{5}\d{4}[A-Z]" r"[1-9A-Z]Z[0-9A-Z]\b"),
            # ==========================
            # Banking
            # ==========================
            # Credit/Debit Card
            "CREDIT_CARD": r"\b(?:\d{4}[- ]?){3}\d{4}\b",
            # Generic Bank Account
            "BANK_ACCOUNT": r"\b\d{8,17}\b",
            # IFSC
            "IFSC": r"\b[A-Z]{4}0[A-Z0-9]{6}\b",
            # US Routing Number
            "ROUTING_NUMBER": r"\b\d{9}\b",
            # UPI
            "UPI_ID": r"\b[\w.-]{2,256}@[A-Za-z]{2,64}\b",
            # ==========================
            # Network / System
            # ==========================
            "IPV4": (
                r"\b(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
                r"(?:\.(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}\b"
            ),
            "IPV6": r"\b(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}\b",
            "MAC_ADDRESS": (r"\b(?:[0-9A-Fa-f]{2}[:-]){5}" r"[0-9A-Fa-f]{2}\b"),
            "UUID": (
                r"\b[0-9a-fA-F]{8}-"
                r"[0-9a-fA-F]{4}-"
                r"[0-9a-fA-F]{4}-"
                r"[0-9a-fA-F]{4}-"
                r"[0-9a-fA-F]{12}\b"
            ),
            # ==========================
            # Miscellaneous
            # ==========================
            "URL": r"https?://[^\s]+|www\.[^\s]+",
            # US ZIP Code
            "ZIP_CODE": r"\b\d{5}(?:-\d{4})?\b",
            # Indian Vehicle Number
            "VEHICLE_NUMBER": (r"\b[A-Z]{2}\d{1,2}[A-Z]{1,3}\d{4}\b"),
        }

    def detect(self, text: str):
        """
        Returns all detected PII grouped by type.
        """
        result = {}

        for pii_type, pattern in self.patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                result[pii_type] = matches

        return result

    def mask(self, text: str):
        """
        Masks all detected PII.
        Example:
            john@gmail.com -> <EMAIL>
            ABCDE1234F -> <PAN>
        """
        masked = text

        for pii_type, pattern in self.patterns.items():
            masked = re.sub(pattern, f"<{pii_type}>", masked)

        return masked
