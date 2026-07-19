import streamlit as st
#Backend (engine + agent)
#Frontend (Streamlit UI)
from engine import AuditEngine
from agent import build_agent

st.title("AI Audit Agent")

file = st.file_uploader("Upload CSV", type=["csv"])

if file:

    engine = AuditEngine(file)
    agent = build_agent(engine)
    print(type(agent))
    query = st.text_input("Ask something")

    if st.button("Run"):
        
        try:
            result = agent.invoke({"messages": [("user", query)]})
            #   st.write(result)
            st.write(result["messages"][-1].content)
        except Exception as e:
            result = "LLM not available. Showing basic insights.\n\n"
            result += str(engine.insights())
        st.write(result)

    st.subheader("Quick Insights")
    st.json(engine.insights())