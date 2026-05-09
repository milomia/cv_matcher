from pydantic import BaseModel
from typing import Literal


class SkillMatch(BaseModel):
    name: str
    score: int  # 0-100
    status: Literal["strong", "partial", "missing"]
    note: str


class Gap(BaseModel):
    title: str
    detail: str


class MatchResult(BaseModel):
    overall_score: int
    verdict: str
    required_skills: list[SkillMatch]
    desirable_skills: list[SkillMatch]
    keyword_hits: list[str]
    keyword_misses: list[str]
    domain_fit: str
    gaps: list[Gap]
    summary: str
