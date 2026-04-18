from fastapi import FastAPI, HTTPException

from app.schemas import RenameStatementRequest, RenameStatementResponse
from app.services.rename_service import RenameError, rename_statement_file


app = FastAPI(
    title="Bank Statement Rename API",
    version="0.1.0",
    description="Local helper API for n8n to rename bank statement PDFs safely.",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/rename-statement", response_model=RenameStatementResponse)
def rename_statement(payload: RenameStatementRequest) -> RenameStatementResponse:
    try:
        return rename_statement_file(payload=payload)
    except RenameError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
