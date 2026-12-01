import uuid
from typing import Dict, Any, Optional
from authority_ladder import AuthorityLevel, AuthorityContext
from reasoning_trace import ReasoningTrace, ReasoningStep

class MockBankAPI:
    def __init__(self):
        self.accounts = {
            "ACC_001": {"balance": 1000000.0, "currency": "USD", "owner": "SovereignTreasury"},
            "ACC_002": {"balance": 500.0, "currency": "USD", "owner": "ExternalEntity"}
        }
        self.transaction_log = []

    def get_balance(self, account_id: str) -> float:
        if account_id not in self.accounts:
            raise ValueError("Account not found")
        return self.accounts[account_id]["balance"]

    def transfer(self, from_acc: str, to_acc: str, amount: float, tx_id: str):
        if from_acc not in self.accounts or to_acc not in self.accounts:
            raise ValueError("Invalid account")
        if self.accounts[from_acc]["balance"] < amount:
            raise ValueError("Insufficient funds")

        self.accounts[from_acc]["balance"] -= amount
        self.accounts[to_acc]["balance"] += amount
        self.transaction_log.append({
            "tx_id": tx_id,
            "from": from_acc,
            "to": to_acc,
            "amount": amount,
            "timestamp": "2026-11-30T00:00:00Z"
        })
        return True

class TreasuryOrchestrator:
    def __init__(self, bank_api: MockBankAPI):
        self.bank = bank_api
        self.traces = {}

    def validate_request(self, context: AuthorityContext, request: Dict[str, Any], trace: ReasoningTrace) -> bool:
        # 1. Verify Authority Level
        required_level = self._get_required_level(request["action"])
        if context.level < required_level:
            trace.decision = "VETOED"
            trace.final_justification = f"Insufficient authority level. Required: {required_level.name}, Actual: {context.level.name}"
            return False

        # 2. Verify Reasoning Trace
        if not trace.steps or len(trace.steps) < 2:
            trace.decision = "VETOED"
            trace.final_justification = "Reasoning trace too shallow. Minimum 2 steps required for financial movement."
            return False

        # 3. Logic check (Simulation of Rule-based or Autonomous check)
        if request["action"] == "transfer" and request["amount"] > 100000:
            if context.level < AuthorityLevel.LEVEL_4_AUTONOMY:
                trace.decision = "VETOED"
                trace.final_justification = "Transfer exceeds Level 3 limit (100k). Level 4 Autonomy required."
                return False

        trace.decision = "APPROVED"
        trace.final_justification = "Reasoning trace validated and authority level sufficient."
        return True

    def _get_required_level(self, action: str) -> AuthorityLevel:
        mapping = {
            "read_balance": AuthorityLevel.LEVEL_1_READ,
            "propose_transfer": AuthorityLevel.LEVEL_2_PROPOSE,
            "transfer": AuthorityLevel.LEVEL_3_RULE,
        }
        return mapping.get(action, AuthorityLevel.LEVEL_4_AUTONOMY)

    def execute_transfer(self, context: AuthorityContext, request: Dict[str, Any], trace: ReasoningTrace):
        if self.validate_request(context, request, trace):
            tx_id = str(uuid.uuid4())
            try:
                self.bank.transfer(request["from"], request["to"], request["amount"], tx_id)
                print(f"SUCCESS: Transfer {tx_id} executed.")
                return tx_id
            except Exception as e:
                print(f"FAILURE: Bank API Error: {e}")
                return None
        else:
            print(f"VETOED: {trace.final_justification}")
            return None
