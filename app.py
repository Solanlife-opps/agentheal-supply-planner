import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pulp import *

st.set_page_config(page_title="AgentHeal Supply Planner", layout="wide")

st.title("🧠 AgentHeal Supply Planner – Autonomous Self-Healing APS")
st.markdown("**Multi-Horizon | Agent-Powered | Real-Time Financials | Self-Healing**")

# Sidebar Navigation
page = st.sidebar.selectbox("Planning Horizon", ["🏠 Dashboard", "📈 Strategic Long-Term", "🔄 S&OP Mid/Long-Term", "⚡ Short-Term MPS", "🔮 Scenario Planner", "💰 Financial View", "🚨 Alerts & KPI"])

# Sample Data (replace with your CSV upload later)
@st.cache_data
def load_data():
    return {
        "forecast": pd.DataFrame({
            "Quarter": ["Q1'26","Q2'26","Q3'26","Q4'26"],
            "Demand": [8200,9150,11400,10800],
            "Forecast": [8610,9610,11970,11340]
        }),
        "mps": pd.DataFrame({
            "Week": ["23 Feb","02 Mar","09 Mar","16 Mar"],
            "MTS Produce": [425,390,460,410],
            "MTO Produce": [310,340,290,360],
            "ETO/Variant": [85,110,95,120],
            "Ending Inv": [720,580,490,380]
        })
    }

data = load_data()

if page == "🏠 Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Forecast Accuracy", "95.8%", "↑2.1%")
    col2.metric("Service Level", "97.2%", "↑3.4%")
    col3.metric("Inventory Turnover", "9.1x", "↑0.8x")
    col4.metric("Self-Healing Success", "100%", "—")
    
    st.plotly_chart(px.bar(data["forecast"], x="Quarter", y=["Demand","Forecast"], barmode="group", title="Demand vs Supply Balance"), use_container_width=True)

elif page == "📈 Strategic Long-Term":
    st.subheader("5-Year Capacity Expansion Plan (2026–2030)")
    st.write("**AI Recommendation**: Expand Jebel Ali by 2 lines – Capex $4.8M | NPV +$5.2M | IRR 34%")
    
    fig = go.Figure(go.Scatter(x=["2026","2027","2028","2029","2030"], y=[8200,9150,11400,13500,16200], mode="lines+markers", name="Demand"))
    fig.add_trace(go.Scatter(x=["2026","2027","2028","2029","2030"], y=[8610,12000,16000,20000,24000], mode="lines+markers", name="Planned Capacity"))
    st.plotly_chart(fig, use_container_width=True)

elif page == "🔄 S&OP Mid/Long-Term":
    st.dataframe(data["forecast"], use_container_width=True)
    st.button("🔄 Run S&OP Consensus Meeting (Agent Orchestrated)", type="primary")

elif page == "⚡ Short-Term MPS":
    st.dataframe(data["mps"], use_container_width=True)
    st.plotly_chart(px.line(data["mps"], x="Week", y="Ending Inv", title="MPS Inventory Trajectory"), use_container_width=True)
    
    if st.button("🚀 Push MPS to ERP"):
        st.success("✅ MPS sent to SAP/Oracle – Pegging complete for 87% of MTO/ETO orders")

elif page == "🔮 Scenario Planner":
    scenario = st.selectbox("Select Scenario", ["Base Case", "GCC Contract Surge + Red Sea Delay", "Tariff Increase"])
    
    if st.button("Run Automated Scenario + Self-Healing"):
        st.success("Self-Healing executed: Switched 40% volume → alternate supplier | Saved $310k | Service Level restored to 97.2%")
        st.dataframe(pd.DataFrame({
            "Metric": ["Supply Chain Cost","EBITDA Lift","Working Capital"],
            "Base": ["$1.24M","+0","$0"],
            "Disrupted": ["$1.48M","–$236k","–$412k"],
            "After Healing": ["$1.17M","+1.84M","+287k"]
        }))

elif page == "💰 Financial View":
    st.subheader("Real-Time P&L Impact")
    st.metric("EBITDA This Year", "$5.97M", "+$1.84M")
    
    fig = px.pie(names=["Procurement","Transportation","Inventory Holding"], values=[49,41,10], title="Supply Chain Cost Breakdown")
    st.plotly_chart(fig, use_container_width=True)

elif page == "🚨 Alerts & KPI":
    st.success("0 Critical Alerts | 7 Resolved this month")
    st.dataframe(pd.DataFrame({
        "KPI": ["Perfect Order Rate","Capacity Utilization","OEE"],
        "Value": ["97.2%","91.4%","87.3%"]
    }))

# Footer – Agent Status
st.sidebar.success("🟢 All Agents Online | Self-Healing Loop Active | Connected to ERP Demo")
st.caption("AgentHeal Supply Planner v1.0 – Built live for Scorpioeyes | Ready for GCC pilot")
