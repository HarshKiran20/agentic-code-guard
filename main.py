from graph import app

def run_code_guard(vulnerable_code: str):
    # Initial State
    initial_state = {
        "code": vulnerable_code,
        "raw_issues": [],
        "audit_report": "",
        "suggested_patch": "",
        "next_step": ""
    }
    
    # Run the Agentic Workflow
    print("🚀 Starting Agentic Code Guard...")
    final_output = app.invoke(initial_state)
    
    print("\n" + "="*30)
    print("FINAL SECURE PATCH:")
    print("="*30)
    print(final_output["suggested_patch"])

if __name__ == "__main__":
    # Example: A piece of code with a SQL Injection vulnerability
    bad_code = """
import sqlite3
def get_user(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # DANGEROUS: String formatting is vulnerable to SQL Injection
    query = "SELECT * FROM users WHERE id = '%s'" % user_id
    cursor.execute(query)
    return cursor.fetchone()
    """
    run_code_guard(bad_code)