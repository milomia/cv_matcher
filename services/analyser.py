import json
import os
import anthropic
from models import MatchResult
from google import genai
from dotenv import load_dotenv
import os
from openai import OpenAI
load_dotenv()

SYSTEM_PROMPT = """You are an expert CV and recruitment analyst.
Always respond with ONLY valid JSON matching the schema exactly. No preamble, no markdown fences."""

ANALYSIS_PROMPT = """Analyse the CV against the job description and return a JSON object with exactly this structure:

{{
  "overall_score": 82,
  "verdict": "Strong match",
  "required_skills": [
    {{"name": "Python", "score": 95, "status": "strong", "note": "5+ years commercial"}}
  ],
  "desirable_skills": [
    {{"name": "Kubernetes", "score": 50, "status": "partial", "note": "Listed, limited detail"}}
  ],
  "keyword_hits": ["Python", "FastAPI"],
  "keyword_misses": ["Scrum", "Streamlit"],
  "domain_fit": "Brief domain fit assessment.",
  "gaps": [
    {{"title": "Agile/Scrum", "detail": "Not mentioned on CV; JD lists it as desirable."}}
  ],
  "summary": "2-3 sentence overall narrative summary."
}}

Rules:
- status must be one of: "strong", "partial", "missing"
- score is 0-100 integer
- Extract ALL required and desirable skills from the JD
- keyword_hits = JD keywords found in the CV
- keyword_misses = JD keywords NOT found in the CV

CV:
{cv_text}

JOB DESCRIPTION:
{jd_text}"""




def get_client() -> anthropic.Anthropic:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY environment variable not set")
    return genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))


async def analyse_match(cv_text: str, jd_text: str) -> MatchResult:
    client = OpenAI()

    response = client.chat.completions.create(
        model="gpt-5.3-chat-latest",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": ANALYSIS_PROMPT.format(
                    cv_text=cv_text,
                    jd_text=jd_text,
                ),
            }
        ],
    )

    raw = response.choices[0].message.content
    # Strip any accidental markdown fences
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

    data = json.loads(raw)
    return MatchResult(**data)
