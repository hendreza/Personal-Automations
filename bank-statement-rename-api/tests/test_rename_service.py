from pathlib import Path

from app.schemas import RenameStatementRequest
from app.services.rename_service import build_filename, extract_month_year, normalize_text



def test_normalize_text() -> None:
    assert normalize_text("Personal Account") == "personal_account"



def test_extract_month_year() -> None:
    month, year = extract_month_year("Statement January 2025.pdf")
    assert month == "january"
    assert year == "2025"



def test_build_filename() -> None:
    assert build_filename("personal", "january", "2025") == "personal_january_2025.pdf"
