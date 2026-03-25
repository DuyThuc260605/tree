from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class RequestSample(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    role: str
    endpoint: str
    method: str
    frequency: float
    session_state: str
    true_label: Optional[str] = None
    rule_decision: Optional[str] = None
    rule_reason: Optional[str] = None  # Explanation for rule-based decision
    ai_decision: Optional[str] = None
    ai_probability: Optional[float] = None
    ai_explanation: Optional[str] = None  # Explanation for AI decision

class ModelRegistry(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    version: str
    trained_at: datetime = Field(default_factory=datetime.utcnow)
    metrics_json: Optional[str] = None
    model_path: str
