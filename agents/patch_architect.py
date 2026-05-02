from langchain_ollama import OllamaLLM
from state import AgentState

llm = OllamaLLM(
    model="deepseek-r1:8b",
    base_url="http://localhost:11434" 
)
def patch_architect_node(state: AgentState):
    """
    Takes the audit report and original code to generate a 
    secure, patched version of the code.
    """
    print("--- GENERATING SECURE PATCH ---")
    
    prompt = f"""
    ### ROLE: SENIOR SOFTWARE ENGINEER
    ### CONTEXT:
    Original Code: {state['code']}
    Security Audit Report: {state['audit_report']}
    
    ### TASK:
    Rewrite the code to fix the security vulnerabilities mentioned in the audit report. 
    Ensure the code remains functional and follows best practices.
    
    ### OUTPUT:
    Provide ONLY the corrected Python code block.
    """

    response = llm.invoke(prompt)
    
    return {
        "suggested_patch": response,
        "next_step": "end"
    }