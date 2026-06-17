import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Regulatory Change Impact Agent", layout="wide")

st.title("🌍 Regulatory Change Impact Agent")
st.caption("Proactive regulatory surveillance & impact mapping for global manufacturers")

# -----------------------------
# Mock regulatory database
# -----------------------------
REGULATIONS = [
    {
        "title": "EU PFAS Restriction Proposal Update",
        "jurisdiction": "EU",
        "type": "NEW REQUIREMENT",
        "status": "Proposal",
        "effective_date": "2026-01-01",
        "impact": "CRITICAL",
        "description": "Broad restriction on PFAS substances across consumer and industrial products.",
        "reference": "REACH Annex XVII (PFAS amendment draft)"
    },
    {
        "title": "US Federal Register - RoHS-aligned electronics update",
        "jurisdiction": "US",
        "type": "AMENDMENT",
        "status": "Final Rule",
        "effective_date": "2025-10-15",
        "impact": "HIGH",
        "description": "Updated restrictions on hazardous substances in electronics manufacturing.",
        "reference": "EPA Docket No. R-2025-EL-03"
    },
    {
        "title": "China SAMR labeling requirement update",
        "jurisdiction": "China",
        "type": "GUIDANCE",
        "status": "Issued",
        "effective_date": "2025-07-01",
        "impact": "MEDIUM",
        "description": "Updated mandatory product labeling requirements for imported goods.",
        "reference": "SAMR Notice No. 18-2025"
    },
    {
        "title": "ISO 14001 Environmental Management Revision",
        "jurisdiction": "Global",
        "type": "AMENDMENT",
        "status": "Draft",
        "effective_date": "2026-06-30",
        "impact": "LOW",
        "description": "Proposed updates to environmental management system requirements.",
        "reference": "ISO/DIS 14001:2026"
    }
]

df = pd.DataFrame(REGULATIONS)

# -----------------------------
# Filters
# -----------------------------
st.sidebar.header("🔎 Filters")

jurisdiction_filter = st.sidebar.multiselect(
    "Jurisdiction",
    options=df["jurisdiction"].unique(),
    default=list(df["jurisdiction"].unique())
)

impact_filter = st.sidebar.multiselect(
    "Impact Level",
    options=df["impact"].unique(),
    default=list(df["impact"].unique())
)

filtered_df = df[
    (df["jurisdiction"].isin(jurisdiction_filter)) &
    (df["impact"].isin(impact_filter))
]

# -----------------------------
# Dashboard metrics
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", len(filtered_df))
col2.metric("Critical", len(filtered_df[filtered_df["impact"] == "CRITICAL"]))
col3.metric("High Impact", len(filtered_df[filtered_df["impact"] == "HIGH"]))
col4.metric("Next Update", datetime.now().strftime("%Y-%m"))

st.divider()

# -----------------------------
# Table view
# -----------------------------
st.subheader("📄 Regulatory Horizon Scan")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# Detailed view
# -----------------------------
st.subheader("📌 Impact Analysis")

for _, row in filtered_df.iterrows():
    with st.expander(f"{row['title']} ({row['impact']})"):
        st.write(f"**Jurisdiction:** {row['jurisdiction']}")
        st.write(f"**Type:** {row['type']}")
        st.write(f"**Status:** {row['status']}")
        st.write(f"**Effective Date:** {row['effective_date']}")
        st.write(f"**Regulatory Reference:** {row['reference']}")
        st.write(f"**Description:** {row['description']}")

        if row["impact"] == "CRITICAL":
            st.error("🚨 Action Required: Sales or market access may be impacted.")
        elif row["impact"] == "HIGH":
            st.warning("⚠️ Engineering review required for compliance.")
        elif row["impact"] == "MEDIUM":
            st.info("ℹ️ Process or labeling updates needed.")
        else:
            st.success("✅ Low impact – documentation update sufficient.")

# -----------------------------
# Simple roadmap generator
# -----------------------------
st.subheader("🛠 Compliance Roadmap")

roadmap = []
for _, r in filtered_df.iterrows():
    if r["impact"] in ["CRITICAL", "HIGH"]:
        roadmap.append({
            "Action": f"Assess compliance gap: {r['title']}",
            "Owner": "Regulatory Affairs / Engineering",
            "Priority": r["impact"],
            "Due Date": r["effective_date"],
            "Effort": "High" if r["impact"] == "CRITICAL" else "Medium"
        })

if roadmap:
    st.dataframe(pd.DataFrame(roadmap), use_container_width=True, hide_index=True)
else:
    st.success("No high-priority actions required.")