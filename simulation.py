import uuid
from authority_ladder import AuthorityLevel, AuthorityContext
from reasoning_trace import ReasoningTrace, ReasoningStep
from treasury_orchestrator import MockBankAPI, TreasuryOrchestrator

def run_simulation():
    print("--- Starting Agentic Treasury Simulation ---\n")

    bank = MockBankAPI()
    treasury = TreasuryOrchestrator(bank)

    # Scenario 1: Failed request due to insufficient authority
    print("Scenario 1: Read-only agent attempts a transfer")
    ctx_read = AuthorityContext(
        level=AuthorityLevel.LEVEL_1_READ,
        permissions={},
        session_id="sess_001",
        user_id="agent_read"
    )
    req_1 = {"action": "transfer", "from": "ACC_001", "to": "ACC_002", "amount": 1000.0}
    trace_1 = ReasoningTrace.create_empty(str(uuid.uuid4()), "req_001")
    trace_1.steps.append(ReasoningStep(1, "Balance is high", "Need to move funds", "Initiating transfer"))
    trace_1.steps.append(ReasoningStep(2, "Target account ready", "Proceeding", "Initiating transfer"))

    treasury.execute_transfer(ctx_read, req_1, trace_1)
    print(f"Decision: {trace_1.decision} | Reason: {trace_1.final_justification}\n")

    # Scenario 2: Failed request due to shallow reasoning
    print("Scenario 2: Rule-based agent with insufficient reasoning")
    ctx_rule = AuthorityContext(
        level=AuthorityLevel.LEVEL_3_RULE,
        permissions={},
        session_id="sess_002",
        user_id="agent_rule"
    )
    req_2 = {"action": "transfer", "from": "ACC_001", "to": "ACC_002", "amount": 1000.0}
    trace_2 = ReasoningTrace.create_empty(str(uuid.uuid4()), "req_002")
    trace_2.steps.append(ReasoningStep(1, "Just do it", "I want to", "Transferring"))

    treasury.execute_transfer(ctx_rule, req_2, trace_2)
    print(f"Decision: {trace_2.decision} | Reason: {trace_2.final_justification}\n")

    # Scenario 3: Successful transfer with proper authority and reasoning
    print("Scenario 3: Rule-based agent with full reasoning")
    ctx_rule_ok = AuthorityContext(
        level=AuthorityLevel.LEVEL_3_RULE,
        permissions={},
        session_id="sess_003",
        user_id="agent_rule_ok"
    )
    req_3 = {"action": "transfer", "from": "ACC_001", "to": "ACC_002", "amount": 5000.0}
    trace_3 = ReasoningTrace.create_empty(str(uuid.uuid4()), "req_003")
    trace_3.steps.append(ReasoningStep(1, "Market volatility detected in Sector A", "Shift capital to liquidity reserve", "Analyzing balance"))
    trace_3.steps.append(ReasoningStep(2, "Reserve account ACC_002 is under-funded", "Align with risk parameters", "Executing transfer"))

    treasury.execute_transfer(ctx_rule_ok, req_3, trace_3)
    print(f"Decision: {trace_3.decision} | Reason: {trace_3.final_justification}\n")

    # Scenario 4: High value transfer requiring Autonomy level
    print("Scenario 4: Rule-based agent attempting high-value transfer")
    req_4 = {"action": "transfer", "from": "ACC_001", "to": "ACC_002", "amount": 200000.0}
    trace_4 = ReasoningTrace.create_empty(str(uuid.uuid4()), "req_004")
    trace_4.steps.append(ReasoningStep(1, "Major strategic pivot", "Move large capital", "Checking limits"))
    trace_4.steps.append(ReasoningStep(2, "Funds available", " Proceeding", "Executing transfer"))

    treasury.execute_transfer(ctx_rule_ok, req_4, trace_4)
    print(f"Decision: {trace_4.decision} | Reason: {trace_4.final_justification}\n")

    print(f"Final Account Balances: {bank.accounts}")

if __name__ == "__main__":
    run_simulation()
