from __future__ import annotations

from pathlib import Path
import re
import shutil

from app.config import ALLOWED_ROOTS, PROCESSED_DIR
from app.schemas import RenameStatementRequest, RenameStatementResponse


MONTHS = {
    "january": "january",
    "jan": "january",
    "february": "february",
    "feb": "february",
    "march": "march",
    "mar": "march",
    "april": "april",
    "apr": "april",
    "may": "may",
    "june": "june",
    "jun": "june",
    "july": "july",
    "jul": "july",
    "august": "august",
    "aug": "august",
    "september": "september",
    "sep": "september",
    "sept": "september",
    "october": "october",
    "oct": "october",
    "november": "november",
    "nov": "november",
    "december": "december",
    "dec": "december",
}


class RenameError(Exception):
    """Raised when the rename request cannot be completed safely."""



def normalize_text(value: str) -> str:
    cleaned_value = re.sub(r"[^a-z0-9]+", "_", value.strip().lower())
    return cleaned_value.strip("_")



def extract_month_year(text: str) -> tuple[str | None, str | None]:
    if not text:
        return None, None

    lowered_text = text.lower()

    month_found = None
    for raw_month, normalized_month in MONTHS.items():
        if re.search(rf"\b{re.escape(raw_month)}\b", lowered_text):
            month_found = normalized_month
            break

    year_match = re.search(r"\b(20\d{2})\b", lowered_text)
    year_found = year_match.group(1) if year_match else None

    return month_found, year_found



def build_filename(account_hint: str, month: str, year: str) -> str:
    return f"{normalize_text(account_hint)}_{month}_{year}.pdf"



def ensure_allowed_path(source_path: Path) -> None:
    resolved_path = source_path.resolve()

    for allowed_root in ALLOWED_ROOTS:
        try:
            resolved_path.relative_to(allowed_root.resolve())
            return
        except ValueError:
            continue

    raise RenameError(f"Path is outside allowed directories: {resolved_path}")



def rename_statement_file(payload: RenameStatementRequest) -> RenameStatementResponse:
    source_path = Path(payload.source_path).expanduser().resolve()
    ensure_allowed_path(source_path)

    if not source_path.exists():
        raise RenameError(f"Source file does not exist: {source_path}")

    if source_path.suffix.lower() != ".pdf":
        raise RenameError("Only PDF files are supported")

    account_hint = normalize_text(payload.account_hint)
    if not account_hint:
        raise RenameError("Account hint is required")

    month, year = extract_month_year(payload.original_filename)

    if not month or not year:
        subject_month, subject_year = extract_month_year(payload.email_subject)
        month = month or subject_month
        year = year or subject_year

    if not month or not year:
        raise RenameError("Could not detect month and year from filename or email subject")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    new_filename = build_filename(account_hint=account_hint, month=month, year=year)
    new_path = (PROCESSED_DIR / new_filename).resolve()
    ensure_allowed_path(new_path)

    if new_path.exists():
        raise RenameError(f"Target file already exists: {new_path}")

    shutil.move(str(source_path), str(new_path))

    return RenameStatementResponse(
        success=True,
        old_path=str(source_path),
        new_path=str(new_path),
        new_filename=new_filename,
        error=None,
    )
