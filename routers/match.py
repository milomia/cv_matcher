from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from models import MatchResult
from services.extractor import extract_text
from services.analyser import analyse_match

router = APIRouter(tags=["match"])


@router.post("/match", response_model=MatchResult)
async def match_cv(
    jd_text: str = Form(..., description="Job description text"),
    cv_file: UploadFile | None = File(None, description="CV file (PDF, DOCX, TXT)"),
    cv_text: str | None = Form(None, description="CV text (alternative to file upload)"),
):
    """
    Match a CV against a job description.

    Supply either cv_file (upload) or cv_text (paste), plus jd_text.
    Returns a structured match report with scores, skill gaps, and keyword coverage.
    """
    if not jd_text.strip():
        raise HTTPException(status_code=422, detail="jd_text must not be empty")

    # Resolve CV content
    if cv_file and cv_file.filename:
        try:
            extracted = await extract_text(cv_file)
        except (ValueError, RuntimeError) as e:
            raise HTTPException(status_code=422, detail=str(e))
    elif cv_text and cv_text.strip():
        extracted = cv_text.strip()
    else:
        raise HTTPException(
            status_code=422,
            detail="Provide either cv_file or cv_text",
        )

    try:
        result = await analyse_match(extracted, jd_text)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {e}")

    return result
