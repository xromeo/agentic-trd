from pydantic import BaseModel, Field


class RiskAnalysis(BaseModel):
    """
    Schema for the output of the Researcher Agent (Risk Assessment).
    """

    risk_score: float = Field(
        description="Risk score from 0.0 (safe) to 10.0 (extreme risk)"
    )
    risk_level: str = Field(
        description="Risk level classification: 'low', 'medium', 'high', 'critical'"
    )
    sentiment_summary: str = Field(description="Summary of the analyzed sentiment")
    justification: str = Field(description="Explanation of the risk assessment")
