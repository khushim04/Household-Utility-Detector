
import os
from typing import TypedDict

from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI

from src.agent.recommendations import build_audit_prompt

load_dotenv()


class AuditState(TypedDict):
    utility_summary: dict
    appliance_summary: object
    anomaly_summary: dict
    forecast_summary: dict
    language: str
    utility_mode: str
    data_source: str
    audit_prompt: str
    audit_report: str


def normalize_language(language):
    return (
        "Hindi"
        if str(language).strip().lower() in {"hindi", "हिंदी"}
        else "English"
    )


def prepare_audit(state: AuditState):
    prompt = build_audit_prompt(
        state["utility_summary"],
        state["appliance_summary"],
        state["anomaly_summary"],
        state["forecast_summary"],
    )

    language = normalize_language(state.get("language", "English"))
    mode = state.get("utility_mode", "both")
    source = state.get("data_source", "Household Data")

    instructions = f"""
IMPORTANT REPORT INSTRUCTIONS:
- Write the complete report in {language}.
- Keep the report short and easy to read.
- Show only important metrics and findings.
- Use bullet points instead of long paragraphs.
- Give only 3 practical recommendations.
- Do not repeat information.
- Clearly identify the data source: {source}.
- Do not call household data synthetic or demonstration data unless its source is Demo Data.
- Do not invent measurements.

UTILITY MODE: {mode}
"""

    return {"audit_prompt": prompt + instructions}


def generate_fallback_audit(state: AuditState):
    utility = state["utility_summary"]
    appliances = state["appliance_summary"]
    anomalies = state["anomaly_summary"]
    forecast = state["forecast_summary"]

    hindi = normalize_language(state.get("language", "English")) == "Hindi"
    mode = state.get("utility_mode", "both")
    source = state.get("data_source", "Household Data")

    def value(data, key):
        return float(data.get(key, 0) or 0)

    lines = []

    if hindi:
        lines.extend([
            "# घरेलू उपयोगिता ऑडिट",
            f"**डेटा स्रोत:** {source}",
            "",
            "## खपत का सारांश",
        ])

        if mode in ("electricity", "both"):
            lines.extend([
                f"- कुल बिजली: {value(utility, 'total_electricity'):.2f} kWh",
                f"- औसत दैनिक बिजली: {value(utility, 'average_electricity'):.2f} kWh",
                f"- बिजली बिल: ₹{value(utility, 'total_electricity_bill'):.2f}",
            ])

        if mode in ("water", "both"):
            lines.extend([
                f"- कुल पानी: {value(utility, 'total_water'):.2f} लीटर",
                f"- औसत दैनिक पानी: {value(utility, 'average_water'):.2f} लीटर",
                f"- पानी का बिल: ₹{value(utility, 'total_water_bill'):.2f}",
            ])

        if mode == "both":
            lines.append(
                f"- कुल अनुमानित बिल: ₹{value(utility, 'total_bill'):.2f}"
            )

        lines.extend(["", "## मुख्य निष्कर्ष"])

        if mode in ("electricity", "both"):
            lines.append(
                f"- बिजली की असामान्य रीडिंग: "
                f"{anomalies.get('electricity_anomalies', 0)}"
            )

        if mode in ("water", "both"):
            lines.append(
                f"- पानी की असामान्य रीडिंग: "
                f"{anomalies.get('water_anomalies', 0)}"
            )

        if mode == "both":
            lines.append(
                f"- कुल असामान्य दिन: {anomalies.get('overall_unusual_days', 0)}"
            )

        if mode in ("electricity", "both"):
            if appliances is not None and not appliances.empty:
                top = appliances.iloc[0]
                lines.append(
                    f"- सबसे अधिक खपत: {top['appliance']} "
                    f"({top['total_energy_kwh']:.2f} kWh)"
                )
            else:
                lines.append("- उपकरणों का डेटा उपलब्ध नहीं है।")

        lines.extend(["", "## अगले 7 दिनों का अनुमान"])

        if mode in ("electricity", "both"):
            lines.append(
                f"- बिजली: {value(forecast, 'total_predicted_electricity'):.2f} kWh"
            )

        if mode in ("water", "both"):
            lines.append(
                f"- पानी: {value(forecast, 'total_predicted_water'):.2f} लीटर"
            )

        if mode == "both":
            lines.append(
                f"- अनुमानित बिल: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )
        elif mode == "electricity":
            lines.append(
                f"- अनुमानित बिजली बिल: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )
        else:
            lines.append(
                f"- अनुमानित पानी का बिल: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )

        lines.extend([
            "",
            "## सुझाव",
        ])

        if mode in ("electricity", "both"):
            lines.append("- AC और अधिक खपत वाले उपकरणों का उपयोग नियंत्रित करें।")

        if mode in ("water", "both"):
            lines.append("- नलों और पाइपों में संभावित रिसाव की जाँच करें।")

        lines.append("- दैनिक खपत की नियमित निगरानी करें।")

        lines.extend([
            "",
            "**नोट:** असामान्य रीडिंग जाँच का संकेत है, खराबी या रिसाव का प्रमाण नहीं। पूर्वानुमान केवल अनुमान हैं।",
        ])

    else:
        lines.extend([
            "# Household Utility Audit",
            f"**Data Source:** {source}",
            "",
            "## Consumption Summary",
        ])

        if mode in ("electricity", "both"):
            lines.extend([
                f"- Total electricity: {value(utility, 'total_electricity'):.2f} kWh",
                f"- Daily average: {value(utility, 'average_electricity'):.2f} kWh",
                f"- Electricity bill: ₹{value(utility, 'total_electricity_bill'):.2f}",
            ])

        if mode in ("water", "both"):
            lines.extend([
                f"- Total water: {value(utility, 'total_water'):.2f} litres",
                f"- Daily average: {value(utility, 'average_water'):.2f} litres",
                f"- Water bill: ₹{value(utility, 'total_water_bill'):.2f}",
            ])

        if mode == "both":
            lines.append(
                f"- Combined estimated bill: ₹{value(utility, 'total_bill'):.2f}"
            )

        lines.extend(["", "## Key Findings"])

        if mode in ("electricity", "both"):
            lines.append(
                f"- Electricity anomalies: {anomalies.get('electricity_anomalies', 0)}"
            )

        if mode in ("water", "both"):
            lines.append(
                f"- Water anomalies: {anomalies.get('water_anomalies', 0)}"
            )

        if mode == "both":
            lines.append(
                f"- Overall unusual days: {anomalies.get('overall_unusual_days', 0)}"
            )

        if mode in ("electricity", "both"):
            if appliances is not None and not appliances.empty:
                top = appliances.iloc[0]
                lines.append(
                    f"- Highest-consuming appliance: {top['appliance']} "
                    f"({top['total_energy_kwh']:.2f} kWh)"
                )
            else:
                lines.append("- No appliance data available.")

        lines.extend(["", "## 7-Day Forecast"])

        if mode in ("electricity", "both"):
            lines.append(
                f"- Electricity: {value(forecast, 'total_predicted_electricity'):.2f} kWh"
            )

        if mode in ("water", "both"):
            lines.append(
                f"- Water: {value(forecast, 'total_predicted_water'):.2f} litres"
            )

        if mode == "both":
            lines.append(
                f"- Estimated combined bill: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )
        elif mode == "electricity":
            lines.append(
                f"- Estimated electricity bill: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )
        else:
            lines.append(
                f"- Estimated water bill: ₹{value(forecast, 'total_predicted_bill'):.2f}"
            )

        lines.extend(["", "## Recommended Actions"])

        if mode in ("electricity", "both"):
            lines.append("- Reduce unnecessary AC and high-power appliance usage.")

        if mode in ("water", "both"):
            lines.append("- Check taps and pipes for possible leaks.")

        lines.append("- Monitor daily consumption regularly.")

        lines.extend([
            "",
            "**Note:** Anomalies require investigation and do not confirm faults or leaks. Forecasts are estimates.",
        ])

    return "\n".join(lines)


def generate_audit(state: AuditState):
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key:
        try:
            llm = ChatOpenAI(
                model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
                temperature=0.3,
                api_key=api_key,
            )

            response = llm.invoke(state["audit_prompt"])
            return {"audit_report": response.content}

        except Exception:
            pass

    return {
        "audit_report": generate_fallback_audit(state)
    }


def create_audit_workflow():
    graph = StateGraph(AuditState)

    graph.add_node("prepare_audit", prepare_audit)
    graph.add_node("generate_audit", generate_audit)

    graph.set_entry_point("prepare_audit")
    graph.add_edge("prepare_audit", "generate_audit")
    graph.add_edge("generate_audit", END)

    return graph.compile()


def run_energy_audit(
    utility_summary,
    appliance_summary,
    anomaly_summary,
    forecast_summary,
    language="English",
    utility_mode="both",
    data_source="Household Data",
):
    workflow = create_audit_workflow()

    initial_state = {
        "utility_summary": utility_summary,
        "appliance_summary": appliance_summary,
        "anomaly_summary": anomaly_summary,
        "forecast_summary": forecast_summary,
        "language": normalize_language(language),
        "utility_mode": str(utility_mode).lower(),
        "data_source": data_source,
        "audit_prompt": "",
        "audit_report": "",
    }

    result = workflow.invoke(initial_state)

    return result["audit_report"]
