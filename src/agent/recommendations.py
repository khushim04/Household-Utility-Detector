
def build_audit_prompt(utility_summary, appliance_summary,
                       anomaly_summary, forecast_summary):

    appliance_text = appliance_summary.to_string(index=False)

    prompt = f"""
You are an intelligent Household Energy and Water Auditor.

Analyze the following household utility information.

IMPORTANT RULES:
1. Use only the supplied data.
2. Never invent consumption values or savings.
3. Do not claim that a leak or appliance fault is confirmed.
4. Explain unusual usage as a possible issue requiring investigation.
5. Give practical and affordable recommendations.
6. Clearly distinguish measured data from estimates.
7. If suggesting savings, explain that actual savings depend
   on household behavior and applicable tariffs.

HOUSEHOLD UTILITY SUMMARY:
{utility_summary}

APPLIANCE-WISE CONSUMPTION:
{appliance_text}

ANOMALY DETECTION SUMMARY:
{anomaly_summary}

NEXT 7 DAYS FORECAST:
{forecast_summary}

Prepare your audit using these sections:

1. Overall Household Consumption Analysis
2. Electricity Usage Analysis
3. Water Usage Analysis
4. Appliance-wise Wastage Observations
5. Unusual Consumption and Possible Causes
6. Electricity-Saving Recommendations
7. Water-Saving Recommendations
8. Seven-Day Forecast Interpretation
9. Final Household Energy Audit Conclusion

Use simple, professional language.
"""

    return prompt
