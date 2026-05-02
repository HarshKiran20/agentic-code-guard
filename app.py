import streamlit as st
from graph import app  # Importing your LangGraph brain
import time

# Page Configuration
st.set_page_config(page_title="Agentic Code Guard", layout="wide")

st.title("🛡️ Agentic Code Guard")
st.markdown("### AI-Driven Security & Logic Auditor for 2026")

# Input Section
st.subheader("Input Your Python Code")
code_input = st.text_area(
    "Paste your vulnerable code here:", 
    height=250, 
    placeholder="e.g., query = 'SELECT * FROM users WHERE id = %s' % user_id"
)

if st.button("🚀 Analyze & Secure"):
    if code_input.strip() == "":
        st.warning("Please enter some code first!")
    else:
        # Initial State
        initial_state = {
            "code": code_input,
            "raw_issues": [],
            "audit_report": "",
            "suggested_patch": "",
            "next_step": ""
        }

        # Step 1: Scanning Phase
        with st.status("🛠️ Agents at work...", expanded=True) as status:
            st.write("🔍 **Scanner Agent:** Running static analysis (Bandit)...")
            # We'll use the graph's internal nodes manually or stream them
            # For this dashboard, we'll invoke the graph and use placeholders for the "live" feel
            
            result = app.invoke(initial_state)
            
            st.write("🧠 **Logic Auditor:** Analyzing intent and verifying flaws...")
            time.sleep(1) # Visual delay for the "Agent" feel
            
            st.write("🏗️ **Patch Architect:** Drafting secure code replacement...")
            status.update(label="✅ Analysis Complete!", state="complete", expanded=False)

        # Output Section: Side-by-Side Comparison
        col1, col2 = st.columns(2)

        with col1:
            st.error("Original Vulnerable Code")
            st.code(code_input, language='python')

        with col2:
            st.success("AI-Secured Code")
            # Cleaning the output (DeepSeek often adds conversational text)
            patch = result["suggested_patch"]
            if "```python" in patch:
                patch = patch.split("```python")[1].split("```")[0]
            st.code(patch, language='python')

        # Detailed Audit Report
        with st.expander("📝 View Full Security Audit Report"):
            st.write(result["audit_report"])