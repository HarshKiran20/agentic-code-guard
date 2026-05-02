from tools.scanner_tool import run_bandit_scan
from state import AgentState

def scanner_node(state: AgentState):
    """
    The Scanner Agent runs the Bandit tool and passes the raw 
    findings to the next agent in the graph.
    """
    print("--- SCANNING CODE FOR VULNERABILITIES ---")
    
    # In a real app, 'code_file.py' would be the file pushed to GitHub
    # For now, let's assume we save the code to a temp file
    temp_file = "temp_to_scan.py"
    with open(temp_file, "w", encoding="utf-8") as f: # Added encoding here
        f.write(state["code"])
    
    # Run the tool we built earlier
    raw_results = run_bandit_scan(temp_file)
    
    # Update state and move to the auditor
    return {
        "raw_issues": [raw_results],
        "next_step": "logic_auditor"
    }