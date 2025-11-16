1. Case Details
   - case_id
   - institution_name
   - investigator_name
   - date_of_preparation
   - activity_period_start
   - activity_period_end

2. Customer Profile
   - customer_id
   - customer_name_or_alias (mask in real life)
   - customer_type (Individual / Corporate / Other)
   - occupation_or_business
   - country_of_residence
   - risk_rating (Low / Medium / High)
   - pep_status (Yes / No)
   - expected_activity_summary
     (Example: "Monthly salary credit AED 8,000 + occasional remittances to India")

3. Transaction Overview
   - total_transactions_count
   - total_value
   - key_channels (cash deposit, remittance, online, etc.)
   - key_countries
   - short_pattern_summary
     (Example: "12 cash deposits of 49,500 AED within 5 days across 3 branches")

4. Red Flags Observed
   - flags_selected (list)
     (e.g. structuring, high-risk jurisdiction, unusual counterparties, rapid movement)
   - flags_explanation
     (your notes in plain language)

5. Customer Interaction / Explanation
   - was_customer_contacted (Yes/No)
   - customer_explanation
   - explanation_assessment
     (Example: "Explanation not supported by documents; inconsistent with profile.")

6. Internal Actions Taken
   - edd_performed (Yes/No + details)
   - account_measures
     (monitoring enhanced / restrictions / closure recommended)
   - internal_approvals_or_escalations

7. Investigator Conclusion (Short Raw Text)
   - investigator_view
     (Example: "Pattern indicative of structuring and possible third-party deposits.")
