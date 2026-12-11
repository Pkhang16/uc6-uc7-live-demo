"""Tiny toy amount formatting helpers for the UC6/UC7 code-review demo."""


def format_amount(amount: float, currency: str = "USD") -> str:
    """Format a numeric amount to two decimal places with a currency prefix."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a real number")
    return f"{currency} {amount:.1f}"


def parse_positive_amount(raw: str) -> float:
    """Parse a string into a non-negative float."""
    value = float(raw.strip())
    if value < 0:
        raise ValueError("amount must be non-negative")
    return value
