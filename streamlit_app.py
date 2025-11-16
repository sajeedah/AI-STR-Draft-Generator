import streamlit as st
from datetime import date

from ai_str_generator import render_narrative, validate_inputs, save_output

# Basic page config
st.set_page_config(
    page_title="AI-Assisted STR Draft Generator",
    layout="wide"
)

st.title("AI-Assisted STR Draft Generator")
st.write(
    "Fill in the case details below. The app will generate a first-draft STR "
    "narrative based on your inputs for review and refinement."
)

# --- FORM ---
with st.form("str_form"):
    # 1. Case Details
    st.subheader("1. Case Details")
    case_id = st.text_input("Case ID", "STR2025-001")
    institution_name = st.text_input("Institution Name", "Licensed Money Exchange")
    investigator_name = st.text_input("Investigator Name", "Mohamed Sajeed")

    col1, col2, col3 = st.columns(3)
    with col1:
        date_of_preparation = st.date_input("Date of Preparation", value=date.today())
    with col2:
        activity_period_start = st.date_input("Activity Period Start", value=date(2025, 10, 1))
    with col3:
        activity_period_end = st.date_input("Activity Period End", value=date(2025, 10, 31))

    # 2. Customer Profile
    st.subheader("2. Customer Profile")
    customer_id = st.text_input("Customer ID", "CUST-9876")
    customer_name_or_alias = st.text_input("Customer Name or Alias (masked)", "Mr. X")
    customer_type = st.selectbox("Customer Type", ["Individual", "Corporate", "Other"], index=0)
    occupation_or_business = st.text_input("Occupation / Business", "Freelance Consultant")
    country_of_residence = st.text_input("Country of Residence", "UAE")

    col4, col5 = st.columns(2)
    with col4:
        risk_rating = st.selectbox("Risk Rating", ["Low", "Medium", "High"], index=1)
    with col5:
        pep_status = st.selectbox("PEP Status", ["No", "Yes"], index=0)

    expected_activity_summary = st.text_area(
        "Expected Activity Summary",
        "Monthly salary credit AED 8,000 + occasional remittances to India"
    )

    # 3. Transaction Overview
    st.subheader("3. Transaction Overview")
    col6, col7 = st.columns(2)
    with col6:
        total_transactions_count = st.text_input("Total Transactions Count", "12")
    with col7:
        total_value_aed = st.text_input("Total Value (AED)", "AED 594,000")

    key_channels = st.text_input("Key Channels", "Cash deposit, Online transfer")
    key_countries = st.text_input("Key Countries Involved", "UAE, India")

    short_pattern_summary = st.text_area(
        "Short Pattern Summary",
        "12 cash deposits of AED 49,500 within 5 days across multiple branches"
    )

    # 4. Red Flags Observed
    st.subheader("4. Red Flags Observed")
    flags_selected = st.text_input(
        "Flags Selected (comma-separated)",
        "Structuring, Unusual cash activity"
    )
    flags_explanation = st.text_area(
        "Flags Explanation",
        "Frequent small cash deposits just below threshold within short period."
    )

    # 5. Customer Interaction / Explanation
    st.subheader("5. Customer Interaction / Explanation")
    was_customer_contacted = st.selectbox("Was Customer Contacted?", ["Yes", "No"], index=0)
    customer_explanation = st.text_area(
        "Customer Explanation",
        "Funds from friends pooled for business setup."
    )
    explanation_assessment = st.text_area(
        "Explanation Assessment",
        "Explanation inconsistent; no documentation provided."
    )

    # 6. Internal Actions Taken
    st.subheader("6. Internal Actions Taken")
    edd_performed = st.text_input(
        "EDD Performed",
        "Yes, Enhanced Due Diligence conducted."
    )
    account_measures = st.text_input(
        "Account Measures",
        "Monitoring continued; account flagged for review."
    )
    internal_approvals_or_escalations = st.text_input(
        "Internal Approvals or Escalations",
        "Escalated to Compliance Manager for STR filing."
    )

    # 7. Investigator Conclusion
    st.subheader("7. Investigator Conclusion")
    investigator_view = st.text_area(
        "Investigator View",
        "Pattern indicative of structuring; recommend STR filing."
    )

    submitted = st.form_submit_button("Generate STR Draft")

# --- HANDLE SUBMISSION ---
if submitted:
    # Build dict for ai_str_generator
    data = {
        "case_id": case_id,
        "institution_name": institution_name,
        "investigator_name": investigator_name,
        "date_of_preparation": date_of_preparation.isoformat(),
        "activity_period_start": activity_period_start.isoformat(),
        "activity_period_end": activity_period_end.isoformat(),
        "customer_id": customer_id,
        "customer_name_or_alias": customer_name_or_alias,
        "customer_type": customer_type,
        "occupation_or_business": occupation_or_business,
        "country_of_residence": country_of_residence,
        "risk_rating": risk_rating,
        "pep_status": pep_status,
        "expected_activity_summary": expected_activity_summary,
        "total_transactions_count": total_transactions_count,
        "total_value_aed": total_value_aed,
        "key_channels": key_channels,
        "key_countries": key_countries,
        "short_pattern_summary": short_pattern_summary,
        "flags_selected": flags_selected,
        "flags_explanation": flags_explanation,
        "was_customer_contacted": was_customer_contacted,
        "customer_explanation": customer_explanation,
        "explanation_assessment": explanation_assessment,
        "edd_performed": edd_performed,
        "account_measures": account_measures,
        "internal_approvals_or_escalations": internal_approvals_or_escalations,
        "investigator_view": investigator_view,
    }

    # Validate required fields
    missing = validate_inputs(data)
    if missing:
        st.error("Missing or invalid fields:")
        for m in missing:
            st.write(f"- {m}")
    else:
        narrative = render_narrative(data)
        out_path = save_output(narrative, case_id)

        st.success(f"STR draft generated and saved to: {out_path}")

        # Download button
        st.download_button(
            label="Download STR Draft (TXT)",
            data=narrative,
            file_name=f"{case_id.replace('/', '-')}_STR_Draft.txt",
            mime="text/plain",
        )

        # Preview in UI
        st.subheader("Preview – STR Draft")
        st.text_area("Generated Narrative", narrative, height=500)
