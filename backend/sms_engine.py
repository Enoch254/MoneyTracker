import re
from datetime import datetime

class SMSParser:
    def __init__(self):
        # Regex patterns for common Kenyan transaction messages
        self.patterns = {
            "MPESA_RECEIVED": r"([A-Z0-9]+) Confirmed\. You have received Ksh([\d,\.]+) from (.*?) on (\d{1,2}/\d{1,2}/\d{2}) at (\d{1,2}:\d{2} [AP]M)",
            "MPESA_SENT": r"([A-Z0-9]+) Confirmed\. Ksh([\d,\.]+) sent to (.*?) on (\d{1,2}/\d{1,2}/\d{2}) at (\d{1,2}:\d{2} [AP]M)",
            "MPESA_PAYBILL": r"([A-Z0-9]+) Confirmed\. Ksh([\d,\.]+) sent to (.*?) for account (.*?) on (\d{1,2}/\d{1,2}/\d{2}) at (\d{1,2}:\d{2} [AP]M)",
            "DEBT_ALERT": r"(loan|debt|overdue|repay|balance of Ksh)([\d,\.]+)?",
        }

    def parse_message(self, text: str):
        """
        Parses a single SMS text and returns a dictionary of details.
        """
        text = text.strip()
        
        # Check for Received
        match = re.search(self.patterns["MPESA_RECEIVED"], text)
        if match:
            return {
                "type": "INCOME",
                "code": match.group(1),
                "amount": float(match.group(2).replace(",", "")),
                "party": match.group(3),
                "date": match.group(4),
                "time": match.group(5),
                "category": "Transfer"
            }

        # Check for Sent
        match = re.search(self.patterns["MPESA_SENT"], text)
        if match:
            return {
                "type": "EXPENSE",
                "code": match.group(1),
                "amount": float(match.group(2).replace(",", "")),
                "party": match.group(3),
                "date": match.group(4),
                "time": match.group(5),
                "category": self._categorize_party(match.group(3))
            }
            
        # Check for Debt Keywords
        if re.search(self.patterns["DEBT_ALERT"], text, re.IGNORECASE):
             return {
                "type": "DEBT_ALERT",
                "raw_text": text,
                "category": "Debt"
            }

        return None

    def _categorize_party(self, party: str) -> str:
        """Simple keyword-based categorization."""
        party = party.lower()
        if "uber" in party or "bolt" in party or "matatu" in party:
            return "Transport"
        if "kplc" in party or "token" in party or "internet" in party:
            return "Utilities"
        if "supermarket" in party or "naivas" in party or "carrefour" in party:
            return "Shopping"
        if "restaurant" in party or "cafe" in party or "java" in party:
            return "Food"
        return "General"
