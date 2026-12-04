from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Customer Churn | Risk Analytics", page_icon="👥", layout="wide")
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "churn_assets" / "deliver"

@st.cache_data
def load_data():
    customers = pd.read_csv(DATA / "churn_features_readable.csv")
    clusters = pd.read_csv(DATA / "churn_clusters.csv")
    profiles = pd.read_csv(DATA / "cluster_profiles.csv")
    return customers.merge(clusters[["CustomerId", "Cluster", "ClusterName"]],
                           on="CustomerId", how="left", validate="one_to_one"), profiles

df, profiles = load_data()
st.title("👥 Customer Churn Intelligence")
st.caption("Customer exploration, K-Means segmentation and churn-risk analysis")

# Sidebar filters
st.sidebar.header("Explore filters")
geo = st.sidebar.multiselect("Geography", sorted(df["Geography"].dropna().unique()),
                             default=sorted(df["Geography"].dropna().unique()))
gender = st.sidebar.multiselect("Gender", sorted(df["Gender"].dropna().unique()),
                                default=sorted(df["Gender"].dropna().unique()))
active = st.sidebar.selectbox("Membership activity", ["All", "Active", "Inactive"])
segment_names = sorted(df["ClusterName"].dropna().unique())
segments = st.sidebar.multiselect("Customer segments", segment_names, default=segment_names)
min_age, max_age = int(df.Age.min()), int(df.Age.max())
age_range = st.sidebar.slider("Age range", min_age, max_age, (min_age, max_age))

view = df[df.Geography.isin(geo) & df.Gender.isin(gender) &
          df.ClusterName.isin(segments) & df.Age.between(*age_range)]
if active == "Active":
    view = view[view.IsActiveMember == 1]
elif active == "Inactive":
    view = view[view.IsActiveMember == 0]

n = len(view)
churn = float(view.Exited.mean()) if n else 0.0
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Customers", f"{n:,}")
c2.metric("Churn rate", f"{churn:.1%}" if n else "—")
c3.metric("Churned", f"{int(view.Exited.sum()):,}")
c4.metric("Avg. balance", f"€{view.Balance.mean():,.0f}" if n else "—")
c5.metric("Active members", f"{int(view.IsActiveMember.sum()):,}")

if view.empty:
    st.warning("No customers match the selected filters. Adjust the sidebar filters.")
    st.stop()

st.subheader("Customer overview")
a, b, c = st.columns(3)
outcome = view.Exited.value_counts().rename(index={0:"Retained", 1:"Churned"}).rename_axis("Outcome").reset_index(name="Customers")
a.plotly_chart(px.pie(outcome, names="Outcome", values="Customers", hole=.55,
                      title="Customer outcome"), use_container_width=True)
age = view.assign(AgeGroup=pd.cut(view.Age, [17,30,40,50,60,100],
                labels=["18–30","31–40","41–50","51–60","60+"])).groupby("AgeGroup", observed=False).Exited.mean().reset_index()
b.plotly_chart(px.bar(age, x="AgeGroup", y="Exited", title="Churn rate by age group",
                      labels={"Exited":"Churn rate","AgeGroup":"Age group"}), use_container_width=True)
products = view.groupby("NumOfProducts").Exited.mean().reset_index()
c.plotly_chart(px.bar(products, x="NumOfProducts", y="Exited", title="Churn rate by products",
                      labels={"Exited":"Churn rate","NumOfProducts":"Number of products"}), use_container_width=True)

d, e, f = st.columns(3)
geo_rate = view.groupby("Geography").Exited.mean().reset_index()
d.plotly_chart(px.bar(geo_rate, x="Geography", y="Exited", title="Churn rate by geography",
                      labels={"Exited":"Churn rate"}), use_container_width=True)
activity = view.groupby("IsActiveMember").Exited.mean().reset_index()
activity["Membership"] = activity.IsActiveMember.map({0:"Inactive",1:"Active"})
e.plotly_chart(px.bar(activity, x="Membership", y="Exited", title="Churn rate by activity",
                      labels={"Exited":"Churn rate"}), use_container_width=True)
balance = view.assign(BalanceBand=pd.cut(view.Balance, bins=[-1,0,25000,50000,75000,100000,150000],
                       labels=["Zero","0–25k","25–50k","50–75k","75–100k","100k+"])).groupby("BalanceBand", observed=False).size().reset_index(name="Customers")
f.plotly_chart(px.bar(balance, x="BalanceBand", y="Customers", title="Customers by balance band"), use_container_width=True)

st.divider()
st.subheader("K-Means customer segmentation")
st.write("The dashboard uses the saved cluster assignments from the clustering workflow; it does not retrain K-Means when filters change.")
prof = profiles.copy()
prof["Churn rate"] = prof["churn_rate"].map(lambda x: f"{x:.1%}")
prof["Customer share"] = prof["share"].map(lambda x: f"{x:.1%}")
st.dataframe(prof[["Cluster","segment","customers","Customer share","Age","Balance","NumOfProducts","IsActiveMember","Churn rate"]]
             .rename(columns={"segment":"Segment","customers":"Customers","Age":"Avg. age","Balance":"Avg. balance",
                              "NumOfProducts":"Avg. products","IsActiveMember":"Active share"}),
             use_container_width=True, hide_index=True)
p1, p2 = st.columns(2)
p1.plotly_chart(px.bar(profiles.sort_values("churn_rate", ascending=False), x="segment", y="churn_rate",
                       title="Churn rate by segment", labels={"segment":"Segment","churn_rate":"Churn rate"}),
                use_container_width=True)
p2.plotly_chart(px.scatter(view, x="Age", y="Balance", color="ClusterName", symbol="ChurnLabel",
                           title="Customer map: age vs balance", hover_data=["Geography","NumOfProducts"]),
                use_container_width=True)

risky = profiles.sort_values("churn_rate", ascending=False).head(1)
if not risky.empty:
    st.info(f"Highest-churn saved segment: **{risky.iloc[0]['segment']}** "
            f"({risky.iloc[0]['churn_rate']:.1%} churn rate).")
with st.expander("View filtered customer records"):
    st.dataframe(view, use_container_width=True, hide_index=True)
st.download_button("Download filtered customer data", view.to_csv(index=False).encode("utf-8"),
                   "filtered_churn_customers.csv", "text/csv")
