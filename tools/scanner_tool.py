import subprocess
import os

def run_bandit_scan(file_path: str):
    """
    Uses the open-source Bandit library to find common security 
    vulnerabilities in Python code.
    """
    try:
        # We run bandit via a subprocess to get the text output
        result = subprocess.run(
            ["bandit", "-r", file_path, "-f", "txt"], 
            capture_output=True, 
            text=True
        )
        return result.stdout
    except Exception as e:
        return f"Error running scanner: {str(e)}"

# Quick test helper (Internal use)
if __name__ == "__main__":
    # Just a dummy file for testing the tool
    with open("test_vuln.py", "w", encoding="utf-8") as f:
        f.write("import os\nos.system('rm -rf /')")
    
    print(run_bandit_scan("test_vuln.py"))