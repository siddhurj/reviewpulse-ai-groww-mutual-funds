import json
from datetime import date
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="ReviewPulse AI", page_icon="📊", layout="wide")
ROOT = Path(__file__).parent
DATA = ROOT / "data" / "groww_mutual_fund_public_feedback.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

st.title("ReviewPulse AI")
st.caption("Groww Mutual Funds · Customer feedback → Product pulse → Customer clarification")
st.info("Demo boundary: the approval gate creates local JSON and email-draft files only. The real Notion append and Gmail draft for the 6 Dec 2026 run were completed separately after explicit human approval. This Streamlit app does not call Gmail/Notion APIs and never sends email.")


def classify(text):
    t = str(text).lower()
    if any(k in t for k in ["ber", "ter", "expense ratio", "brokerage", "levies", "direct plan", "regular plan", "mf prime", "direct vs regular"]):
        return "Plan and fee clarity (BER/TER; Direct/Regular)"
    if any(k in t for k in ["invested amount", "discrepancy", "dashboard", "portfolio display", "consumer court", "clarification"]):
        return "Portfolio accuracy, transparency and trust"
    if any(k in t for k in ["sip", "nav", "unit", "allot", "returns", "order request", "cut-off"]):
        return "Order and SIP status / NAV visibility"
    if any(k in t for k in ["new to investing", "overwhelmed", "beginner", "confused", "statement of account", "soa", "demat"]):
        return "Beginner education and holding-format clarity"
    return "Other / manual review"

required = {"review_id", "date", "source", "source_url", "product_scope", "review_text"}
uploaded = st.sidebar.file_uploader("Upload feedback CSV", type=["csv"])
try:
    df = pd.read_csv(uploaded) if uploaded else pd.read_csv(DATA)
except Exception as exc:
    st.error(f"Could not read the CSV: {exc}")
    st.stop()

missing = required - set(df.columns)
if missing:
    st.error("Missing required columns: " + ", ".join(sorted(missing)))
    st.stop()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["suggested_theme"] = df["review_text"].apply(classify)
if "theme" not in df.columns:
    df["theme"] = df["suggested_theme"]
else:
    df["theme"] = df["theme"].fillna(df["suggested_theme"])

with st.sidebar:
    st.subheader("Review window")
    start = st.date_input("From", value=date(2026, 9, 14))
    end = st.date_input("To", value=date(2026, 12, 6))
    st.caption("The supplied sample is limited and non-representative.")

filtered = df[(df["date"].dt.date >= start) & (df["date"].dt.date <= end)].copy()
if filtered.empty:
    st.warning("No feedback falls within this date range.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Feedback posts", len(filtered))
col2.metric("Distinct discussions", filtered["source_url"].nunique())
col3.metric("Suggested themes", filtered["suggested_theme"].nunique())

tab1, tab2, tab3, tab4 = st.tabs(["1 · Feedback", "2 · Theme analysis", "3 · Outputs", "4 · Approval"])

with tab1:
    st.subheader("Customer feedback sample")
    cols = [x for x in ["review_id", "date", "source", "product_scope", "theme", "review_text", "source_url", "confidence"] if x in filtered.columns]
    st.dataframe(filtered[cols], use_container_width=True, hide_index=True)
    st.download_button("Download filtered feedback CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_feedback.csv", "text/csv")

with tab2:
    st.subheader("Theme suggestions")
    st.caption("Keyword-assisted suggestions. Review and edit labels; the classifier does not establish root causes or prevalence.")
    options = sorted(set(filtered["suggested_theme"].tolist() + ["Other / manual review"]))
    for idx, row in filtered.iterrows():
        current = row["theme"] if row["theme"] in options else row["suggested_theme"]
        filtered.loc[idx, "theme"] = st.selectbox(
            f"{row['review_id']} · {str(row['review_text'])[:95]}",
            options, index=options.index(current), key=f"theme_{row['review_id']}"
        )
    counts = filtered["theme"].value_counts().head(5)
    st.bar_chart(counts)
    st.write("Top themes:", ", ".join(counts.head(3).index.tolist()))

with tab3:
    st.subheader("Weekly product pulse")
    pulse = (OUT / "weekly_product_pulse.md").read_text(encoding="utf-8")
    st.markdown(pulse)
    st.download_button("Download weekly pulse", pulse, "weekly_product_pulse.md", "text/markdown")
    st.divider()
    st.subheader("Customer fee explainer")
    fee = (OUT / "fee_explainer.md").read_text(encoding="utf-8")
    st.markdown(fee)
    st.download_button("Download fee explainer", fee, "fee_explainer.md", "text/markdown")

with tab4:
    st.subheader("Human approval gate")
    st.warning("Read the source evidence and both outputs before approving. The button below only creates local demo files; it does not trigger the separate live Notion or Gmail actions.")
    st.markdown("**Local demo actions after approval**\n- Write the structured record to `outputs/approval_record.json`\n- Prepare `outputs/gmail_draft_text.txt`\n- Never send an email")
    reviewed = st.checkbox("I have reviewed the feedback, theme labels, weekly pulse and fee explainer.")
    approved = st.checkbox("I explicitly approve creating these local demo files.")
    if st.button("Approve and create local demo files", type="primary", disabled=not (reviewed and approved)):
        top_themes = filtered["theme"].value_counts().head(3).index.tolist()
        record = {
            "date": date.today().isoformat(),
            "top_themes": top_themes,
            "weekly_pulse": pulse,
            "identified_fee_issue": {
                "issue": "Potential customer confusion between the BER shown as the primary expense-ratio figure on Groww and the broader TER.",
                "evidence": "One independent Groww-specific BER/TER discussion in the 10-post sample.",
                "recurrence_established": False
            },
            "explanation_bullets": [line[2:].replace("**", "") for line in fee.splitlines() if line.startswith("- ")],
            "source_links": ["https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio", "https://www.amfiindia.com/ter-of-mf-schemes"],
            "approval_status": "APPROVED_IN_LOCAL_DEMO",
            "sample_size": len(filtered),
            "distinct_discussions": int(filtered["source_url"].nunique()),
            "note": "Local demo only; no external Notion/Gmail action was called."
        }
        record_text = json.dumps(record, indent=2, ensure_ascii=False)
        (OUT / "approval_record.json").write_text(record_text, encoding="utf-8")
        email = "Subject: Weekly Product Pulse + Customer Clarification —\n\n" + pulse + "\n\n" + fee
        (OUT / "gmail_draft_text.txt").write_text(email, encoding="utf-8")
        st.success("Local approval record and email-draft text created. No external service was called and no email was sent.")
        st.download_button("Download approval record", record_text, "approval_record.json", "application/json")
        st.download_button("Download email draft text", email, "gmail_draft_text.txt", "text/plain")
