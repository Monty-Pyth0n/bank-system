from decimal import Decimal, InvalidOperation
from uuid import uuid4

from src.exceptions import InvalidOperationError

ALLOWED_CURRENCIES = frozenset({"RUB", "USD", "EUR", "KZT", "CNY"})

Amount = Decimal | int | float | str

def validate_amount(amount: Amount) -> Decimal:
    """Convert an amount to Decimal and validate it."""
    if isinstance(amount, bool):
        raise InvalidOperationError("Amount must be a number.")

    try:
        value = Decimal(str(amount))
    except (InvalidOperation, ValueError, TypeError):
        raise InvalidOperationError("Amount must be a valid number.") from None

    if not value.is_finite():
        raise InvalidOperationError("Amount must be finite.")

    if value < 0:
        raise InvalidOperationError("Amount cannot be negative.")

    return value

def validate_currency(currency: str) -> str:
    """Validate currency code."""
    if not isinstance(currency, str) or not currency.strip():
        raise InvalidOperationError(
            "Currency must be a string and cannot be empty."
            )

    currency = currency.strip().upper()
    if currency not in ALLOWED_CURRENCIES:
        raise InvalidOperationError(
            f"Currency '{currency}' is not supported. "
            f"Allowed: {', '.join(sorted(ALLOWED_CURRENCIES))}"
        )
    return currency

def generate_account_number() -> str:
    return uuid4().hex[:8].upper()

def build_account_table(rows: list[tuple[str, object]]) -> str:
    label_width = 20
    value_width = 20

    sep = "-" * (label_width + value_width + 3)  # +3 = space + "|" + space

    lines = [sep]
    for label, value in rows[:-1]:
        lines.append(f"{label:<{label_width}} | {value:>{value_width}}")
    lines.append(sep)
    lines.append(f"{rows[-1][0]:<{label_width}} | {rows[-1][1]:>{value_width}}")
    return "\n".join(lines)+"\n"
