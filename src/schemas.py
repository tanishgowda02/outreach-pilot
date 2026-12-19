from pydantic import BaseModel, Field


class JobSummary(BaseModel):
    company_name: str
    role_title: str
    required_skills: list[str] = Field(default_factory=list)
    pain_points: list[str] = Field(default_factory=list)


class ProjectMatch(BaseModel):
    project_name: str
    why_it_fits: str


class ResumeMatchResult(BaseModel):
    matches: list[ProjectMatch] = Field(default_factory=list)


class OutreachCritique(BaseModel):
    score: int = Field(ge=1, le=10)
    passed: bool
    feedback: str
    cited_urls: list[str] = Field(default_factory=list)