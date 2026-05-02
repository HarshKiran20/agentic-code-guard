from langchain_ollama import OllamaLLM
from state import AgentState

# Initialize our Local Model
# Ensure you ran: ollama pull deepseek-r1:8b
llm = OllamaLLM(
    model="deepseek-r1:8b",
    base_url="http://localhost:11434" 
)
def logic_auditor_node(state: AgentState):
    """
    The Logic Auditor takes the raw code and the scanner's findings
    and performs a 'Deep Review' to find logical security flaws.
    """
    
    code_to_review = state.get("code", "")
    raw_findings = state.get("raw_issues", [])

    prompt = f"""
    ### ROLE: SENIOR SECURITY AUDITOR
    ### TASK: Review the following Python code for logical vulnerabilities.
    
    RAW SCANNER FINDINGS: {raw_findings}
    
    CODE CONTENT:
    {code_to_review}
    
    ### INSTRUCTIONS:
    1. Verify if the 'Raw Scanner Findings' are real threats or False Positives.
    2. Look for Logic Flaws (e.g., missing authentication, broken access control).
    3. Output your reasoning clearly.
    """

    # Call the local DeepSeek model
    response = llm.invoke(prompt)
    
    # Update the state with the Auditor's report
    return {
        "audit_report": response,
        "next_step": "patch_architect"
    }