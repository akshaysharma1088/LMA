# app.py
# Streamlit: Loan Lifecycle Control Tower (Hackathon Skeleton)

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import Dict, List, Optional

import pandas as pd
import streamlit as st


# -----------------------------
# Mock Data (replace later)
# -----------------------------
def seed_data() -> Dict[str, pd.DataFrame]:
    facilities = pd.DataFrame(
        [
            {
                "facility_id": "FAC-001",
                "facility_name": "Atlas Industries – Term Loan B",
                "borrower": "Atlas Industries",
                "role": "Agent",
                "maturity_date": "2030-06-30",
                "esg_flag": True,
                "risk_badge": "Amber",
                "next_due_item": "Compliance Cert",
                "next_due_date": "2026-01-10",
                "last_updated": "2025-12-10",
                "exposure_usd_m": 500,
            },
            {
                "facility_id": "FAC-002",
                "facility_name": "Northwind Logistics – Revolver",
                "borrower": "Northwind Logistics",
                "role": "Lender",
                "maturity_date": "2028-09-15",
                "esg_flag": False,
                "risk_badge": "Green",
                "next_due_item": "Financial Statements",
                "next_due_date": "2026-02-01",
                "last_updated": "2025-12-08",
                "exposure_usd_m": 225,
            },
            {
                "facility_id": "FAC-003",
                "facility_name": "Saffron Retail – Term Loan A",
                "borrower": "Saffron Retail",
                "role": "Agent",
                "maturity_date": "2029-03-31",
                "esg_flag": True,
                "risk_badge": "Red",
                "next_due_item": "Leverage Covenant Test",
                "next_due_date": "2025-12-20",
                "last_updated": "2025-12-11",
                "exposure_usd_m": 310,
            },
        ]
    )

    documents = pd.DataFrame(
        [
            {
                "doc_id": "DOC-1001",
                "facility_id": "FAC-001",
                "doc_type": "Credit Agreement",
                "version": "v1",
                "uploaded_at": "2025-12-01",
                "uploaded_by": "ops@bank.com",
                "parse_status": "Parsed",
                "coverage": "18/20",
            },
            {
                "doc_id": "DOC-1002",
                "facility_id": "FAC-001",
                "doc_type": "Amendment",
                "version": "v2",
                "uploaded_at": "2025-12-09",
                "uploaded_by": "counsel@firm.com",
                "parse_status": "Needs review",
                "coverage": "12/20",
            },
            {
                "doc_id": "DOC-2001",
                "facility_id": "FAC-003",
                "doc_type": "ESG Schedule",
                "version": "v1",
                "uploaded_at": "2025-12-06",
                "uploaded_by": "esg@borrower.com",
                "parse_status": "Parsed",
                "coverage": "8/8",
            },
        ]
    )

    extracted_fields = pd.DataFrame(
        [
            {"doc_id": "DOC-1001", "field": "Maturity Date", "value": "2030-06-30", "confidence": "High"},
            {"doc_id": "DOC-1001", "field": "Currency", "value": "USD", "confidence": "High"},
            {"doc_id": "DOC-1001", "field": "Reporting Frequency", "value": "Quarterly", "confidence": "Med"},
            {"doc_id": "DOC-1001", "field": "Leverage Covenant", "value": "≤ 4.0x", "confidence": "Med"},
            {"doc_id": "DOC-1002", "field": "Pricing Change", "value": "+25 bps", "confidence": "Low"},
        ]
    )

    obligations = pd.DataFrame(
        [
            {
                "obligation_id": "OB-001",
                "facility_id": "FAC-001",
                "obligation": "Compliance Certificate",
                "due_date": "2026-01-10",
                "frequency": "Quarterly",
                "status": "Not started",
                "owner": "Ops",
                "evidence": "",
            },
            {
                "obligation_id": "OB-002",
                "facility_id": "FAC-001",
                "obligation": "Financial Statements",
                "due_date": "2026-01-20",
                "frequency": "Quarterly",
                "status": "In progress",
                "owner": "Borrower",
                "evidence": "",
            },
            {
                "obligation_id": "OB-003",
                "facility_id": "FAC-003",
                "obligation": "Leverage Covenant Test",
                "due_date": "2025-12-20",
                "frequency": "Quarterly",
                "status": "Overdue",
                "owner": "Agent",
                "evidence": "",
            },
        ]
    )

    covenants = pd.DataFrame(
        [
            {"covenant_id": "COV-01", "facility_id": "FAC-001", "name": "Leverage Ratio", "threshold": "≤ 4.0x", "current": "3.7x", "status": "Watch"},
            {"covenant_id": "COV-02", "facility_id": "FAC-001", "name": "Interest Coverage", "threshold": "≥ 2.0x", "current": "2.6x", "status": "Safe"},
            {"covenant_id": "COV-03", "facility_id": "FAC-003", "name": "Leverage Ratio", "threshold": "≤ 3.5x", "current": "3.8x", "status": "Breach"},
        ]
    )

    amendments = pd.DataFrame(
        [
            {
                "amd_id": "AMD-001",
                "facility_id": "FAC-001",
                "number": "Amendment #2",
                "status": "Under review",
                "uploaded_at": "2025-12-09",
                "change_summary": "Pricing +25 bps; reporting cadence clarified",
                "approvals_required": 7,
            },
            {
                "amd_id": "AMD-002",
                "facility_id": "FAC-003",
                "number": "Amendment #1",
                "status": "Signed",
                "uploaded_at": "2025-11-28",
                "change_summary": "Covenant threshold reset for Q4",
                "approvals_required": 5,
            },
        ]
    )

    activity = pd.DataFrame(
        [
            {"facility_id": "FAC-001", "date": "2025-12-01", "event": "Credit agreement uploaded"},
            {"facility_id": "FAC-001", "date": "2025-12-09", "event": "Amendment uploaded – approvals pending"},
            {"facility_id": "FAC-003", "date": "2025-12-11", "event": "Covenant test flagged – potential breach"},
        ]
    )

    esg = pd.DataFrame(
        [
            {"facility_id": "FAC-001", "kpi": "CO₂ intensity reduction", "target": "5% YoY", "current": "3% YoY", "period": "FY2025", "impact": "No margin benefit"},
            {"facility_id": "FAC-003", "kpi": "Renewable energy usage", "target": "≥ 40%", "current": "38%", "period": "Q4 2025", "impact": "Margin step-up risk"},
        ]
    )

    return {
        "facilities": facilities,
        "documents": documents,
        "extracted_fields": extracted_fields,
        "obligations": obligations,
        "covenants": covenants,
        "amendments": amendments,
        "activity": activity,
        "esg": esg,
    }


# -----------------------------
# Helpers
# -----------------------------
def as_date(s: str) -> dt.date:
    return dt.datetime.strptime(s, "%Y-%m-%d").date()


def due_within(df: pd.DataFrame, date_col: str, days: int) -> pd.DataFrame:
    today = dt.date.today()
    end = today + dt.timedelta(days=days)
    tmp = df.copy()
    tmp[date_col] = tmp[date_col].apply(as_date)
    return tmp[(tmp[date_col] >= today) & (tmp[date_col] <= end)]


def badge_to_score(badge: str) -> int:
    mapping = {"Green": 1, "Amber": 2, "Red": 3}
    return mapping.get(badge, 0)


def render_alerts(fac_df: pd.DataFrame, ob_df: pd.DataFrame, cov_df: pd.DataFrame, facility_id: Optional[str] = None) -> None:
    if facility_id:
        fac_df = fac_df[fac_df["facility_id"] == facility_id]
        ob_df = ob_df[ob_df["facility_id"] == facility_id]
        cov_df = cov_df[cov_df["facility_id"] == facility_id]

    # Upcoming obligations
    upcoming = due_within(ob_df, "due_date", 30).sort_values("due_date").head(5)
    for _, r in upcoming.iterrows():
        st.warning(f"Upcoming: {r['obligation']} due {r['due_date']} (Owner: {r['owner']})")

    # Breach / Watch covenants
    risk_cov = cov_df[cov_df["status"].isin(["Watch", "Breach"])].head(5)
    for _, r in risk_cov.iterrows():
        if r["status"] == "Breach":
            st.error(f"Breach: {r['name']} current {r['current']} vs threshold {r['threshold']}")
        else:
            st.info(f"Watch: {r['name']} current {r['current']} vs threshold {r['threshold']}")


# -----------------------------
# Screens
# -----------------------------
def screen_portfolio(data: Dict[str, pd.DataFrame]) -> None:
    fac = data["facilities"].copy()
    ob = data["obligations"]
    cov = data["covenants"]
    amd = data["amendments"]

    # KPIs
    upcoming_30 = len(due_within(ob, "due_date", 30))
    high_risk = (fac["risk_badge"] == "Red").sum()
    in_progress_amds = (amd["status"] != "Signed").sum()

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Facilities", f"{len(fac)}")
    k2.metric("Exposure (USD M)", f"{fac['exposure_usd_m'].sum():,.0f}")
    k3.metric("Upcoming (30d)", f"{upcoming_30}")
    k4.metric("High Risk", f"{high_risk}")
    k5.metric("Amendments In Progress", f"{in_progress_amds}")

    st.divider()

    # Main table
    fac_view = fac[
        [
            "facility_name",
            "borrower",
            "role",
            "maturity_date",
            "next_due_item",
            "next_due_date",
            "risk_badge",
            "esg_flag",
            "last_updated",
        ]
    ].copy()

    st.subheader("Facilities")
    st.dataframe(fac_view, use_container_width=True, hide_index=True)

    st.subheader("Alerts")
    render_alerts(fac, ob, cov)


def screen_loan_detail(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    fac = data["facilities"]
    ob = data["obligations"]
    cov = data["covenants"]
    act = data["activity"]

    row = fac[fac["facility_id"] == facility_id].iloc[0]

    st.markdown(
        f"""
### {row['facility_name']}
**Borrower:** {row['borrower']} &nbsp; | &nbsp; **Role:** {row['role']} &nbsp; | &nbsp; **Risk:** {row['risk_badge']} &nbsp; | &nbsp; **ESG:** {"Yes" if row['esg_flag'] else "No"}
"""
    )

    a, b, c = st.columns([1.2, 1.6, 1.2])

    with a:
        st.subheader("Timeline")
        timeline = act[act["facility_id"] == facility_id].sort_values("date", ascending=False)
        if timeline.empty:
            st.caption("No activity yet.")
        else:
            for _, r in timeline.iterrows():
                st.markdown(f"- **{r['date']}** — {r['event']}")

    with b:
        st.subheader("Key Terms (Demo)")
        kt1, kt2 = st.columns(2)
        kt1.metric("Maturity", row["maturity_date"])
        kt2.metric("Next Due", row["next_due_date"])

        st.markdown("**Extraction confidence (demo):**")
        st.progress(0.78, text="Field coverage: 78% (mock)")

        st.markdown("**Quick Summary (demo):**")
        st.write(
            "Facility terms consolidated from documents. Upcoming obligations and covenant status are tracked below."
        )

        st.divider()
        st.subheader("Next Obligations")
        ob_f = ob[ob["facility_id"] == facility_id].sort_values("due_date").head(5)
        st.dataframe(ob_f[["obligation", "due_date", "status", "owner"]], use_container_width=True, hide_index=True)

    with c:
        st.subheader("Risk & Actions")
        render_alerts(fac, ob, cov, facility_id=facility_id)

        st.divider()
        st.subheader("Action Checklist")
        if st.button("Generate Action Checklist", use_container_width=True):
            st.success("Checklist generated (demo).")
            st.write(
                [
                    "Confirm borrower owner for upcoming compliance certificate",
                    "Review amendment changes and route for approvals",
                    "Validate leverage ratio inputs for next test window",
                ]
            )

        st.button("Upload Document (demo)", use_container_width=True)
        st.button("Export Summary (demo)", use_container_width=True)


def screen_documents(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    docs = data["documents"]
    fields = data["extracted_fields"]

    st.subheader("Documents")
    d = docs[docs["facility_id"] == facility_id].copy()
    if d.empty:
        st.info("No documents uploaded for this facility yet.")
        return

    st.dataframe(
        d[["doc_type", "version", "uploaded_at", "uploaded_by", "parse_status", "coverage"]],
        use_container_width=True,
        hide_index=True,
    )

    st.divider()
    st.subheader("Document Viewer (Demo)")
    doc_ids = d["doc_id"].tolist()
    selected = st.selectbox("Select a document", doc_ids)

    left, right = st.columns([1.3, 1.0])
    with left:
        st.caption("PDF preview placeholder (use Figma / embed later).")
        st.info("Preview area — in demo, show a screenshot or placeholder image.")

    with right:
        st.caption("Extracted fields")
        f = fields[fields["doc_id"] == selected]
        if f.empty:
            st.warning("No extracted fields found (demo).")
        else:
            st.dataframe(f[["field", "value", "confidence"]], use_container_width=True, hide_index=True)
            st.button("Edit extracted fields (demo)", use_container_width=True)


def screen_obligations_covenants(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    ob = data["obligations"]
    cov = data["covenants"]

    st.subheader("Obligations")
    ob_f = ob[ob["facility_id"] == facility_id].copy()
    if ob_f.empty:
        st.info("No obligations configured yet.")
    else:
        st.dataframe(
            ob_f[["obligation", "due_date", "frequency", "status", "owner"]],
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    st.subheader("Covenant Monitoring")
    cov_f = cov[cov["facility_id"] == facility_id].copy()
    if cov_f.empty:
        st.info("No covenants configured yet.")
        return

    for _, r in cov_f.iterrows():
        cols = st.columns([1.8, 1.0, 1.0, 1.0])
        cols[0].markdown(f"**{r['name']}**")
        cols[1].markdown(f"Threshold: `{r['threshold']}`")
        cols[2].markdown(f"Current: `{r['current']}`")
        if r["status"] == "Breach":
            cols[3].error("Breach")
        elif r["status"] == "Watch":
            cols[3].warning("Watch")
        else:
            cols[3].success("Safe")


def screen_amendments(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    amd = data["amendments"]

    st.subheader("Amendments")
    a = amd[amd["facility_id"] == facility_id].copy()
    if a.empty:
        st.info("No amendments found.")
        return

    st.dataframe(
        a[["number", "status", "uploaded_at", "approvals_required", "change_summary"]],
        use_container_width=True,
        hide_index=True,
    )

    st.divider()
    st.subheader("Amendment Compare (Demo)")
    sel = st.selectbox("Select an amendment", a["amd_id"].tolist())
    st.caption("Before vs After (mock comparison)")

    compare = pd.DataFrame(
        [
            {"term": "Maturity Date", "before": "2030-06-30", "after": "2030-06-30"},
            {"term": "Pricing", "before": "SOFR + 275", "after": "SOFR + 300"},
            {"term": "Leverage Covenant", "before": "≤ 4.0x", "after": "≤ 4.25x (temporary)"},
        ]
    )
    st.dataframe(compare, use_container_width=True, hide_index=True)


def screen_esg(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    esg = data["esg"]
    e = esg[esg["facility_id"] == facility_id].copy()

    st.subheader("ESG KPI Tracker")
    if e.empty:
        st.info("No ESG KPIs configured for this facility.")
        return

    st.dataframe(e[["kpi", "target", "current", "period", "impact"]], use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("ESG Compliance (Demo)")
    st.warning("Next ESG reporting due in 21 days (mock).")
    st.info("Data gap: Energy usage source not linked (mock).")


def screen_audit(data: Dict[str, pd.DataFrame], facility_id: str) -> None:
    act = data["activity"]
    st.subheader("Audit / Activity Log")
    a = act[act["facility_id"] == facility_id].sort_values("date", ascending=False)
    if a.empty:
        st.info("No activity yet.")
        return
    st.dataframe(a[["date", "event"]], use_container_width=True, hide_index=True)


# -----------------------------
# App
# -----------------------------
def main() -> None:
    st.set_page_config(page_title="Loan Lifecycle Control Tower", layout="wide")
    st.title("Loan Lifecycle Control Tower")
    st.caption("Hackathon prototype — single source of truth for obligations, covenants, and amendments.")

    if "data" not in st.session_state:
        st.session_state["data"] = seed_data()

    data = st.session_state["data"]
    facilities = data["facilities"]

    # Sidebar controls
    st.sidebar.header("Navigate")
    pages = [
        "Portfolio Overview",
        "Loan Detail",
        "Documents",
        "Obligations & Covenants",
        "Amendments",
        "ESG",
        "Audit / Activity Log",
    ]
    page = st.sidebar.radio("Page", pages)

    st.sidebar.divider()
    facility_labels = facilities.apply(lambda r: f"{r['facility_id']} — {r['facility_name']}", axis=1).tolist()
    chosen_label = st.sidebar.selectbox("Facility", facility_labels)
    facility_id = chosen_label.split(" — ")[0].strip()

    # Filters (Portfolio relevant but kept global for demo simplicity)
    st.sidebar.divider()
    risk_filter = st.sidebar.multiselect("Risk", ["Green", "Amber", "Red"], default=["Green", "Amber", "Red"])
    esg_only = st.sidebar.checkbox("ESG only", value=False)

    # Apply filters to portfolio table only (simple)
    if page == "Portfolio Overview":
        fac = data["facilities"].copy()
        fac = fac[fac["risk_badge"].isin(risk_filter)]
        if esg_only:
            fac = fac[fac["esg_flag"] == True]
        # temporarily replace just for portfolio screen
        tmp = dict(data)
        tmp["facilities"] = fac
        screen_portfolio(tmp)
        return

    # Page routing
    if page == "Loan Detail":
        screen_loan_detail(data, facility_id)
    elif page == "Documents":
        screen_documents(data, facility_id)
    elif page == "Obligations & Covenants":
        screen_obligations_covenants(data, facility_id)
    elif page == "Amendments":
        screen_amendments(data, facility_id)
    elif page == "ESG":
        screen_esg(data, facility_id)
    else:
        screen_audit(data, facility_id)


if __name__ == "__main__":
    main()