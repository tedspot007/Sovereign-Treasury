import datetime
import json
from dataclasses import dataclass, asdict, field
from typing import List, Any, Optional, Dict

@dataclass
class ReasoningStep:
    step: int
    observation: str
    deduction: str
    action_taken: str
    timestamp: str = field(default_factory=lambda: datetime.datetime.utcnow().isoformat())

@dataclass
class ReasoningTrace:
    trace_id: str
    request_id: str
    decision: str  # APPROVED / VETOED
    steps: List[ReasoningStep]
    final_justification: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)

    @classmethod
    def create_empty(cls, trace_id: str, request_id: str):
        return cls(
            trace_id=trace_id,
            request_id=request_id,
            decision="PENDING",
            steps=[],
            final_justification=""
        )
