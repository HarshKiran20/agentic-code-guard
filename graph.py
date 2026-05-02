from langgraph.graph import StateGraph, END
from state import AgentState
from agents.scanner import scanner_node
from agents.logic_auditor import logic_auditor_node
from agents.patch_architect import patch_architect_node

# 1. Initialize the Graph with our State schema
builder = StateGraph(AgentState)

# 2. Add the Nodes
builder.add_node("scanner", scanner_node)
builder.add_node("logic_auditor", logic_auditor_node)
builder.add_node("patch_architect", patch_architect_node)

# 3. Define the Flow (Edges)
builder.set_entry_point("scanner")
builder.add_edge("scanner", "logic_auditor")
builder.add_edge("logic_auditor", "patch_architect")
builder.add_edge("patch_architect", END)

# 4. Compile it into an executable app
app = builder.compile()