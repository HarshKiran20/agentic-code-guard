from typing import TypedDict, List, Annotated
import operator

class AgentState(TypedDict):
    # The actual code content we are reviewing
    code: str
    
    # List of issues found by static tools (e.g., Bandit)
    raw_issues: List[str]
    
    # Detailed reasoning from our Logic Auditor (LLM)
    audit_report: str
    
    # The final code patch suggested by the Architect
    suggested_patch: str
    
    # Current status to guide the graph flow
    next_step: str