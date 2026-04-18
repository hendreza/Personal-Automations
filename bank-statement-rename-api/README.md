# Bank Statement Rename API

Small local FastAPI service for use with n8n.

## What it does
- Accepts a local PDF path from n8n
- Reads the original filename and email subject
- Detects month and year
- Renames the file to `{account}_{month}_{year}.pdf`
- Moves the file into the processed folder
- Rejects duplicates and unsafe paths

## Example output
- `personal_january_2025.pdf`
- `joint_february_2025.pdf`
- `business_march_2025.pdf`

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Update `.env` with your real absolute folders.

## Run locally
```bash
source .venv/bin/activate
set -a
source .env
set +a
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

## Health check
```bash
curl http://127.0.0.1:8000/health
```

## Rename request
```bash
curl -X POST http://127.0.0.1:8000/rename-statement \
  -H "Content-Type: application/json" \
  -d '{
    "source_path": "/absolute/path/to/bank-statement-rename-api/data/incoming/test.pdf",
    "account_hint": "personal",
    "original_filename": "Statement January 2025.pdf",
    "email_subject": "Your January 2025 statement is ready"
  }'
```

## Suggested n8n pattern
1. Email trigger downloads the PDF.
2. Save the PDF into `data/incoming`.
3. Use an HTTP Request node to call `POST /rename-statement`.
4. Use the response `new_path` or `new_filename` for the next step.

## Safe Git notes
- Do not commit real PDFs.
- Do not commit a real `.env`.
- Do not hardcode real mailbox addresses or Drive folder IDs.
- Commit workflow logic and fake samples only.
