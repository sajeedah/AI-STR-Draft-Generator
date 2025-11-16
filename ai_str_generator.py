import json
import os
from string import Template
from datetime import datetime

INPUT_PATH = "sample_input.json"
OUTPUT_DIR = "outputs"

REQUIRED_FIELDS = [
    "case_id", "institution_name", "investigator_name",
    "date_of_preparation", "activity_period_start", "activity_period_end",
    "customer_id", "customer_type", "country_of_residence",
    "risk_rating", "pep_status", "total_transactions_count",
    "total_value_aed", "key_channels", "short_pattern_summary",
    "investigator_view"
]
prompt_template = Template("""
CASE METADATA
Case ID: ${case_id}
Institution: ${institution_name}
Investigator: ${investigator_name}
Date of Preparation: ${date_of_preparation}
Activity Period: ${activity_period_start} to ${activity_period_end}

CUSTOMER PROFILE & RELATIONSHIP
Customer ID: ${customer_id}
Customer Type: ${customer_type}
Occupation / Business: ${occupation_or_business}
Country of Residence: ${country_of_residence}
Risk Rating: ${risk_rating}, PEP Status: ${pep_status}
Expected Activity: ${expected_activity_summary}

SUMMARY OF SUSPICIOUS ACTIVITY
During the review period, ${customer_name_or_alias} conducted ${total_transactions_count} transactions totaling ${total_value_aed}.
The pattern (${short_pattern_summary}) is inconsistent with the expected profile and suggests potential ${flags_selected}.
Activity occurred via ${key_channels} involving ${key_countries}.

DETAILED DESCRIPTION OF ACTIVITY
${flags_explanation}

CUSTOMER INTERACTION / EXPLANATION
Customer Contacted: ${was_customer_contacted}
Customer Explanation: ${customer_explanation}
Assessment: ${explanation_assessment}

INTERNAL ACTIONS TAKEN
EDD: ${edd_performed}
Account Measures: ${account_measures}
Internal Escalation: ${internal_approvals_or_escalations}

INVESTIGATOR'S CONCLUSION
${investigator_view}

RECOMMENDATION
Proceed with STR filing due to activity consistent with structuring behavior.

LIMITATIONS / NOTES
Draft auto-generated using structured case data for review and editing.
""")

def load_inputs(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def validate_inputs(data: dict) -> list:
    missing = [k for k in REQUIRED_FIELDS if not data.get(k)]
    # light date sanity check (no parsing exceptions)
    for k in ["date_of_preparation", "activity_period_start", "activity_period_end"]:
        try:
            _ = datetime.fromisoformat(data.get(k, ""))
        except Exception:
            missing.append(f"{k} (invalid date format; use YYYY-MM-DD)")
    return sorted(set(missing))

def safe_get(data: dict, key: str, default: str = "Not available in provided inputs."):
    val = data.get(key)
    return val if (val is not None and str(val).strip() != "") else default
def normalize_flags(s: str) -> str:
    if not s:
        return "Not available in provided inputs."
    items = [i.strip().title() for i in s.split(",") if i.strip()]
    return ", ".join(items) if items else "Not available in provided inputs."

def render_narrative(data: dict) -> str:
    # fill defaults for optional keys to prevent KeyError
    keys = {
        "occupation_or_business": safe_get(data, "occupation_or_business"),
        "customer_name_or_alias": safe_get(data, "customer_name_or_alias", "the customer"),
        "key_countries": safe_get(data, "key_countries", "Not specified"),
        "flags_selected": normalize_flags(safe_get(data, "flags_selected", "")),
        "flags_explanation": safe_get(data, "flags_explanation", "No detailed explanation provided."),
        "was_customer_contacted": safe_get(data, "was_customer_contacted", "No"),
        "customer_explanation": safe_get(data, "customer_explanation", "Not provided"),
        "explanation_assessment": safe_get(data, "explanation_assessment", "Not provided"),
        "edd_performed": safe_get(data, "edd_performed", "Not recorded"),
        "account_measures": safe_get(data, "account_measures", "Not recorded"),
        "internal_approvals_or_escalations": safe_get(data, "internal_approvals_or_escalations", "Not recorded"),
        "expected_activity_summary": safe_get(data, "expected_activity_summary", "Not provided"),
        # required ones can be read directly
        "case_id": data["case_id"],
        "institution_name": data["institution_name"],
        "investigator_name": data["investigator_name"],
        "date_of_preparation": data["date_of_preparation"],
        "activity_period_start": data["activity_period_start"],
        "activity_period_end": data["activity_period_end"],
        "customer_id": data["customer_id"],
        "customer_type": data["customer_type"],
        "country_of_residence": data["country_of_residence"],
        "risk_rating": data["risk_rating"],
        "pep_status": data["pep_status"],
        "total_transactions_count": data["total_transactions_count"],
        "total_value_aed": data["total_value_aed"],
        "key_channels": data["key_channels"],
        "short_pattern_summary": data["short_pattern_summary"],
        "investigator_view": data["investigator_view"]
    }
    return prompt_template.substitute(keys)

def save_output(text: str, case_id: str):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = f"{case_id.replace('/', '-')}_STR_Draft.txt"
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path

if __name__ == "__main__":
    data = load_inputs(INPUT_PATH)
    missing = validate_inputs(data)
    if missing:
        print("⚠ Missing or invalid fields:")
        for m in missing:
            print(" -", m)
        print("\nPlease fix these in sample_input.json and re-run.")
        raise SystemExit(1)

    narrative = render_narrative(data)

    print("\n================= AI-GENERATED STR DRAFT =================\n")
    print(narrative)

    out_path = save_output(narrative, data["case_id"])
    print(f"\n✅ Saved draft to: {out_path}")
