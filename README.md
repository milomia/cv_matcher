# CV Matcher — FastAPI

Match a CV against a job description using Claude AI.

## Setup

```bash
cd cv_matcher
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
uvicorn main:app --reload
```

Then open http://localhost:8000

## API

### POST /api/match

Form fields:
- `jd_text` (required) — job description text
- `cv_file` (optional) — CV file upload (PDF, DOCX, TXT)
- `cv_text` (optional) — CV as plain text (alternative to file)

Supply either `cv_file` or `cv_text`.

### Example with curl

```bash
# File upload
curl -X POST http://localhost:8000/api/match \
  -F "jd_text=We need a senior Python developer..." \
  -F "cv_file=@/path/to/cv.pdf"

# Plain text
curl -X POST http://localhost:8000/api/match \
  -F "jd_text=We need a senior Python developer..." \
  -F "cv_text=John Smith, Senior Python Developer..."
```

## Project layout

```
cv_matcher/
├── main.py               # FastAPI app + CORS + static files
├── requirements.txt
├── models/
│   └── __init__.py       # Pydantic response models
├── routers/
│   └── match.py          # POST /api/match endpoint
├── services/
│   ├── extractor.py      # PDF/DOCX/TXT text extraction
│   └── analyser.py       # Anthropic API call + parsing
└── static/
    └── index.html        # Browser UI
```

## Docs

FastAPI auto-generates interactive docs at:
- http://localhost:8000/docs  (Swagger UI)
- http://localhost:8000/redoc
