from enum import IntEnum
from dataclasses import dataclass
from typing import Optional, Dict, Any

class AuthorityLevel(IntEnum):
    LEVEL_1_READ = 1       # Read-only: Can view balances and history
    LEVEL_2_PROPOSE = 2     # Proposed Action: Can suggest moves, requires human approval
    LEVEL_3_RULE = 3        # Rule-based Execution: Can execute if predefined rules are met
    LEVEL_4_AUTONOMY = 4   # Full Autonomy: Can execute based on reasoning trace

@dataclass
class AuthorityContext:
    level: AuthorityLevel
    permissions: Dict[str, Any]
    session_id: str
    user_id: str
