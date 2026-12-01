from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Diabetes Analysis Studio",page_icon="◈",layout="wide")
st.markdown("<style>.stApp{background:#10151d;color:#f2eee2}[data-testid=stSidebar]{background:#171d27}div[data-testid=stMetric]{background:#1b222d;padding:14px;border:1px solid #363c47;border-radius:10px}</style>",unsafe_allow_html=True)
st.title("Diabetes Analysis Studio")
st.caption("Explore the repository dataset, distributions, and feature relationships.")
path=Path("Data/diabetes.csv")
if not path.exists(): st.error("Expected Data/diabetes.csv from the repository root."); st.stop()
df=pd.read_csv(path)
target=st.sidebar.selectbox("Outcome column",df.columns,index=len(df.columns)-1)
st.info("Exploratory view of the repository data. Associations shown here are not clinical advice or causal evidence.")
a,b,c=st.columns(3)
a.metric("Rows",f"{len(df):,}"); b.metric("Features",len(df.columns)-1); c.metric("Missing cells",f"{int(df.isna().sum().sum()):,}")
left,right=st.columns(2)
with left:
    st.subheader("Outcome balance")
    st.bar_chart(df[target].value_counts(dropna=False).sort_index())
with right:
    st.subheader("Missing values")
    missing=df.isna().sum().sort_values(ascending=False).head(12)
    st.bar_chart(missing)
features=[c for c in df.select_dtypes(include="number").columns if c!=target]
if features:
    x=st.selectbox("Compare numeric feature",features)
    st.subheader(f"{x} by {target}")
    st.bar_chart(df.groupby(target,dropna=False)[x].mean())
with st.expander("Inspect dataset"):
    st.dataframe(df.head(100),use_container_width=True)
    st.caption("Use the notebook for the full analysis and methodology.")
