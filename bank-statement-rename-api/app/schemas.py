from pydantic import BaseModel, Field


class RenameStatementRequest(BaseModel):
    source_path: str = Field(..., description="Absolute path to the downloaded PDF file")
    account_hint: str = Field(..., description="Safe account label such as personal, joint, or business")
    original_filename: str = Field(default="", description="Original attachment filename from email")
    email_subject: str = Field(default="", description="Email subject line")


class RenameStatementResponse(BaseModel):
    success: bool
    old_path: str | None = None
    new_path: str | None = None
    new_filename: str | None = None
    error: str | None = None
