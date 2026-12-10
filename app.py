import streamlit as st
import pandas as pd
import plotly.express as px
import re
from pathlib import Path

import pytesseract
import shutil

tesseract_path = shutil.which("tesseract")

if not tesseract_path:
    windows_path = Path(
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )
    if windows_path.exists():
        tesseract_path = str(windows_path)

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

from src.agent.workflow import run_energy_audit
from src.analytics.consumption import (
    get_utility_summary,
    get_appliance_summary,
)
from src.analytics.anomaly import detect_all_anomalies
from src.analytics.forecasting import (
    forecast_utility_consumption,
    get_forecast_summary,
)


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Household Utility Detector",
    page_icon="🏠",
    layout="wide",
)


# ---------------- LANGUAGE TEXT ----------------

TEXT = {
    "English": {
        "app_title": "Household Electricity & Water Wastage Detector",
        "tagline": "Smart household utility monitoring, anomaly detection and consumption forecasting.",
        "language": "Language / भाषा",
        "mode": "Choose Utility Mode / उपयोगिता चुनें",
        "electricity_only": "Electricity Only",
        "water_only": "Water Only",
        "both": "Both Electricity & Water",
        "navigation": "Navigation",
        "select_dashboard": "Select Dashboard",
        "demo_note": "Demo application using synthetically generated household data.",
        "overview": "Overview",
        "electricity": "Electricity Analysis",
        "water": "Water Analysis",
        "appliance": "Appliance Analysis",
        "anomaly": "Anomaly Detection",
        "forecast": "Consumption Forecast",
        "auditor": "AI Energy Auditor",
        "overview_title": "Household Utility Overview",
        "total_electricity": "Total Electricity",
        "total_water": "Total Water",
        "total_bill": "Estimated Total Bill",
        "daily_electricity": "Daily Electricity Consumption",
        "daily_water": "Daily Water Consumption",
        "electricity_over_time": "Electricity Usage Over Time",
        "water_over_time": "Water Usage Over Time",
        "recent_records": "Recent Utility Records",
        "electricity_title": "⚡ Electricity Consumption Analysis",
        "average_daily": "Average Daily Usage",
        "maximum_daily": "Maximum Daily Usage",
        "daily_electricity_chart": "Daily Electricity Consumption",
        "electricity_bill_history": "Electricity Bill History",
        "daily_electricity_cost": "Daily Electricity Cost",
        "water_title": "💧 Water Consumption Analysis",
        "daily_water_chart": "Daily Water Consumption",
        "daily_water_cost": "Daily Water Cost",
        "appliance_title": "🔌 Appliance-wise Energy Analysis",
        "appliance_pie": "Electricity Consumption by Appliance",
        "appliance_details": "Appliance Consumption Details",
        "highest_appliance": "Highest energy-consuming appliance",
        "anomaly_title": "🚨 Unusual Consumption Detection",
        "electricity_anomalies": "Electricity Anomalies",
        "water_anomalies": "Water Anomalies",
        "unusual_days": "Overall Unusual Days",
        "electricity_anomaly_chart": "Electricity Anomaly Detection",
        "water_anomaly_chart": "Water Anomaly Detection",
        "unusual_records": "Unusual Consumption Records",
        "no_unusual": "No unusual consumption detected.",
        "anomaly_warning": (
            "An unusual reading is an indication for investigation, "
            "not proof of a water leak or faulty appliance. "
            "Detection uses the IQR statistical method."
        ),
        "forecast_title": "📈 Next 7 Days Consumption Forecast",
        "predicted_electricity": "Predicted Electricity",
        "predicted_water": "Predicted Water",
        "predicted_bill": "Predicted Total Bill",
        "forecast_electricity": "Forecasted Electricity",
        "forecast_water": "Forecasted Water",
        "electricity_forecast_chart": "7-Day Electricity Forecast",
        "water_forecast_chart": "7-Day Water Forecast",
        "forecast_details": "Forecast Details",
        "forecast_note": (
            "Forecasts use the average of the most recent seven days "
            "as a constant daily baseline. They are estimates, not "
            "guaranteed future consumption."
        ),
        "auditor_title": "🤖 AI Household Energy Auditor",
        "auditor_description": (
            "Generate a household electricity and water consumption audit "
            "using the configured LangGraph workflow."
        ),
        "audit_input": "Audit Input Summary",
        "generate_audit": "Generate AI Energy Audit",
        "audit_spinner": "AI Energy Auditor is analyzing your household data...",
        "audit_error": "Unable to generate audit",
        "audit_report": "AI Energy Audit Report",
        "download_report": "Download Audit Report",
        "bill_label": "Bill (₹)",
        "date": "Date",
        "electricity_units": "Electricity (kWh)",
        "water_units": "Water (L)",
        "electricity_status": "Electricity Status",
        "water_status": "Water Status",
        "language_note": (
            "The dashboard interface follows the selected language. "
            "The AI-generated report language depends on the prompt configured "
            "inside src/agent/workflow.py."
        ),
        "choose_mode_note": "Only the sections relevant to your selected utility mode are shown.",
        "data_input": "Manual Household Data Input",
        "data_source": "Data Source",
        "demo_data": "Demo Data",
        "my_data": "My Household Data",
    },
    "Hindi": {
        "app_title": "घरेलू बिजली और पानी की बर्बादी पहचान प्रणाली",
        "tagline": "घर की बिजली और पानी की खपत की निगरानी, असामान्य खपत की पहचान और पूर्वानुमान।",
        "language": "भाषा / Language",
        "mode": "उपयोगिता चुनें / Choose Utility Mode",
        "electricity_only": "केवल बिजली",
        "water_only": "केवल पानी",
        "both": "बिजली और पानी दोनों",
        "navigation": "नेविगेशन",
        "select_dashboard": "डैशबोर्ड चुनें",
        "demo_note": "यह एप्लिकेशन उदाहरण के लिए बनाए गए कृत्रिम घरेलू डेटा का उपयोग करता है।",
        "overview": "मुख्य डैशबोर्ड",
        "electricity": "बिजली विश्लेषण",
        "water": "पानी विश्लेषण",
        "appliance": "उपकरण के अनुसार विश्लेषण",
        "anomaly": "असामान्य खपत की पहचान",
        "forecast": "खपत का पूर्वानुमान",
        "auditor": "AI ऊर्जा सलाहकार",
        "overview_title": "घरेलू उपयोगिता का सारांश",
        "total_electricity": "कुल बिजली खपत",
        "total_water": "कुल पानी की खपत",
        "total_bill": "अनुमानित कुल बिल",
        "daily_electricity": "दैनिक बिजली की खपत",
        "daily_water": "दैनिक पानी की खपत",
        "electricity_over_time": "समय के साथ बिजली की खपत",
        "water_over_time": "समय के साथ पानी की खपत",
        "recent_records": "हाल के उपयोगिता रिकॉर्ड",
        "electricity_title": "⚡ बिजली की खपत का विश्लेषण",
        "average_daily": "औसत दैनिक खपत",
        "maximum_daily": "अधिकतम दैनिक खपत",
        "daily_electricity_chart": "दैनिक बिजली की खपत",
        "electricity_bill_history": "बिजली बिल का इतिहास",
        "daily_electricity_cost": "दैनिक बिजली की लागत",
        "water_title": "💧 पानी की खपत का विश्लेषण",
        "daily_water_chart": "दैनिक पानी की खपत",
        "daily_water_cost": "दैनिक पानी की लागत",
        "appliance_title": "🔌 उपकरण के अनुसार बिजली की खपत",
        "appliance_pie": "उपकरण के अनुसार बिजली की खपत",
        "appliance_details": "उपकरण की खपत का विवरण",
        "highest_appliance": "सबसे अधिक बिजली खपत करने वाला उपकरण",
        "anomaly_title": "🚨 असामान्य खपत की पहचान",
        "electricity_anomalies": "बिजली की असामान्य रीडिंग",
        "water_anomalies": "पानी की असामान्य रीडिंग",
        "unusual_days": "कुल असामान्य दिन",
        "electricity_anomaly_chart": "बिजली की असामान्य खपत",
        "water_anomaly_chart": "पानी की असामान्य खपत",
        "unusual_records": "असामान्य खपत के रिकॉर्ड",
        "no_unusual": "कोई असामान्य खपत नहीं मिली।",
        "anomaly_warning": (
            "असामान्य रीडिंग की जांच की जानी चाहिए। यह अपने आप में पानी के "
            "रिसाव या खराब उपकरण का प्रमाण नहीं है। पहचान के लिए IQR "
            "सांख्यिकीय विधि का उपयोग किया गया है।"
        ),
        "forecast_title": "📈 अगले 7 दिनों की खपत का पूर्वानुमान",
        "predicted_electricity": "अनुमानित बिजली खपत",
        "predicted_water": "अनुमानित पानी की खपत",
        "predicted_bill": "अनुमानित कुल बिल",
        "forecast_electricity": "बिजली का पूर्वानुमान",
        "forecast_water": "पानी का पूर्वानुमान",
        "electricity_forecast_chart": "7 दिनों की बिजली खपत का पूर्वानुमान",
        "water_forecast_chart": "7 दिनों की पानी की खपत का पूर्वानुमान",
        "forecast_details": "पूर्वानुमान का विवरण",
        "forecast_note": (
            "पूर्वानुमान हाल के सात दिनों की औसत दैनिक खपत पर आधारित है। "
            "ये केवल अनुमान हैं, भविष्य की वास्तविक खपत की गारंटी नहीं।"
        ),
        "auditor_title": "🤖 AI घरेलू ऊर्जा सलाहकार",
        "auditor_description": (
            "कॉन्फ़िगर किए गए LangGraph वर्कफ़्लो की मदद से घरेलू बिजली "
            "और पानी की खपत की रिपोर्ट तैयार करें।"
        ),
        "audit_input": "विश्लेषण के लिए इनपुट सारांश",
        "generate_audit": "AI ऊर्जा रिपोर्ट तैयार करें",
        "audit_spinner": "AI ऊर्जा सलाहकार आपके घरेलू डेटा का विश्लेषण कर रहा है...",
        "audit_error": "रिपोर्ट तैयार नहीं हो सकी",
        "audit_report": "AI ऊर्जा विश्लेषण रिपोर्ट",
        "download_report": "रिपोर्ट डाउनलोड करें",
        "bill_label": "बिल (₹)",
        "date": "तारीख",
        "electricity_units": "बिजली (kWh)",
        "water_units": "पानी (लीटर)",
        "electricity_status": "बिजली की स्थिति",
        "water_status": "पानी की स्थिति",
        "language_note": (
            "डैशबोर्ड की भाषा आपके चयन के अनुसार बदलेगी। AI द्वारा तैयार "
            "रिपोर्ट की भाषा src/agent/workflow.py में दिए गए prompt पर निर्भर करेगी।"
        ),
        "choose_mode_note": "आपके चुने हुए विकल्प से संबंधित अनुभाग ही दिखाए जाएंगे।",
        "data_input": "अपने घर का डेटा दर्ज करें",
        "data_source": "डेटा का स्रोत",
        "demo_data": "डेमो डेटा",
        "my_data": "मेरे घर का डेटा",
    },
}


# ---------------- SIDEBAR SETTINGS ----------------

st.sidebar.title("🏠 Household Utility Detector")

language_choice = st.sidebar.selectbox(
    "Language / भाषा",
    ["English", "Hindi"],
    index=0,
)

T = TEXT[language_choice]

mode_options = {
    T["electricity_only"]: "electricity",
    T["water_only"]: "water",
    T["both"]: "both",
}

selected_mode_label = st.sidebar.radio(
    T["mode"],
    list(mode_options.keys()),
    index=2,
)
utility_mode = mode_options[selected_mode_label]

source_options = [T["demo_data"], T["my_data"]]
selected_source = st.sidebar.radio(T["data_source"], source_options, index=0)
use_manual_data = selected_source == T["my_data"]

st.title(f"🏠 {T['app_title']}")
st.caption(T["tagline"])
st.caption(T["choose_mode_note"])


# ---------------- LOAD DATA AND PERSISTENT USER STORAGE ----------------

BASE_DIR = Path(__file__).resolve().parent
UTILITY_PATH = BASE_DIR / "data" / "raw" / "daily_utility.csv"
APPLIANCE_PATH = BASE_DIR / "data" / "raw" / "appliance_usage.csv"

USER_DATA_DIR = BASE_DIR / "data" / "user_data"
BILL_UPLOAD_DIR = USER_DATA_DIR / "uploaded_bills"
MANUAL_UTILITY_PATH = USER_DATA_DIR / "utility_readings.csv"
MANUAL_APPLIANCE_PATH = USER_DATA_DIR / "appliance_readings.csv"
BILL_RECORDS_PATH = USER_DATA_DIR / "bill_records.csv"

USER_DATA_DIR.mkdir(parents=True, exist_ok=True)
BILL_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

UTILITY_COLUMNS = [
    "date", "electricity_kwh", "water_liters",
    "electricity_bill_inr", "water_bill_inr",
]
APPLIANCE_COLUMNS = [
    "date", "appliance", "rated_power_w", "hours_used", "energy_kwh",
]
BILL_COLUMNS = [
    "bill_date", "utility_type", "billing_period", "units",
    "amount_inr", "file_name", "saved_file",
]


@st.cache_data
def load_data():
    utility_data = pd.read_csv(UTILITY_PATH)
    appliance_data = pd.read_csv(APPLIANCE_PATH)
    utility_data["date"] = pd.to_datetime(utility_data["date"])
    appliance_data["date"] = pd.to_datetime(appliance_data["date"])
    return utility_data, appliance_data


def read_saved_csv(path, columns, date_columns):
    if path.exists():
        frame = pd.read_csv(path)
        for col in date_columns:
            if col in frame.columns:
                frame[col] = pd.to_datetime(frame[col], errors="coerce")
        for col in columns:
            if col not in frame.columns:
                frame[col] = "" if col == "appliance" else 0
        return frame[columns]
    return pd.DataFrame(columns=columns)


def extract_bill_text(uploaded_file):
    """Extract text from text PDFs or OCR photos/scanned PDFs using Tesseract."""
    if uploaded_file is None:
        return "", "No bill selected."
    file_bytes = uploaded_file.getvalue()
    suffix = Path(uploaded_file.name).suffix.lower()
    try:
        import io
        from PIL import Image, ImageOps, ImageEnhance
        import pytesseract

        def ocr_image(image):
            image = ImageOps.grayscale(image)
            image = ImageEnhance.Contrast(image).enhance(2)
            return pytesseract.image_to_string(image, config="--psm 6")

        if suffix in (".jpg", ".jpeg", ".png"):
            text = ocr_image(Image.open(io.BytesIO(file_bytes)))
            return text, "Image OCR completed." if text.strip() else "No readable text found. Please enter the values manually."

        if suffix == ".pdf":
            # First try selectable text in the PDF.
            try:
                from pypdf import PdfReader
                reader = PdfReader(io.BytesIO(file_bytes))
                text = "\n".join(page.extract_text() or "" for page in reader.pages)
                if len(text.strip()) >= 20:
                    return text, "PDF text extracted. Please verify the values."
            except Exception:
                pass
            # Scanned/image-only PDF: render pages and OCR them.
            import fitz
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            page_text = []
            for page in doc[:5]:
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                image = Image.open(io.BytesIO(pix.tobytes("png")))
                page_text.append(ocr_image(image))
            text = "\n".join(page_text)
            return text, "Scanned PDF OCR completed." if text.strip() else "No readable text found. Please enter the values manually."
    except ImportError as exc:
        return "", f"OCR dependency missing ({exc.name}). Install the packages listed in requirements."
    except Exception as exc:
        message = str(exc)
        if "tesseract" in message.lower() or "executable" in message.lower():
            return "", "Tesseract OCR engine is not installed or not on PATH. Install Tesseract for Windows, then restart the terminal."
        return "", f"Could not extract text: {message}. You can still enter values manually."
    return "", "Unsupported file type."


def parse_bill_fields(text):
    """Conservative best-effort extraction; uncertain fields stay blank/zero for review."""
    result = {"bill_date": None, "billing_period": "", "units": 0.0, "amount": 0.0}
    if not text:
        return result
    # Date candidates: dd/mm/yyyy, dd-mm-yyyy, yyyy-mm-dd.
    date_matches = re.findall(r"\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})\b", text)
    for candidate in date_matches:
        parsed = pd.to_datetime(candidate, dayfirst=True, errors="coerce")
        if pd.notna(parsed):
            result["bill_date"] = parsed.date()
            break
    period = re.search(r"(?im)(?:billing period|bill period|period)\s*[:#-]?\s*([^\n]{5,50})", text)
    if period:
        result["billing_period"] = period.group(1).strip(" :")[:60]
    lines = text.splitlines()
    unit_patterns = [r"(?i)(?:units? consumed|consumption|kwh|units)\s*[:=]?\s*([0-9,]+(?:\.[0-9]+)?)", r"(?i)([0-9,]+(?:\.[0-9]+)?)\s*(?:kwh|units)\b"]
    for line in lines:
        for pattern in unit_patterns:
            match = re.search(pattern, line)
            if match:
                try:
                    result["units"] = float(match.group(1).replace(",", ""))
                    raise StopIteration
                except StopIteration:
                    break
                except ValueError:
                    pass
        if result["units"] > 0:
            break
    amount_patterns = [r"(?i)(?:total amount|amount payable|net amount|bill amount|total due|payable)\s*[:=₹ ]*([0-9,]+(?:\.[0-9]{1,2})?)", r"(?i)₹\s*([0-9,]+(?:\.[0-9]{1,2})?)"]
    for line in lines:
        for pattern in amount_patterns:
            match = re.search(pattern, line)
            if match:
                try:
                    result["amount"] = float(match.group(1).replace(",", ""))
                    break
                except ValueError:
                    pass
        if result["amount"] > 0:
            break
    return result


try:
    demo_utility_df, demo_appliance_df = load_data()
except FileNotFoundError:
    st.error(
        "Dataset files not found. Please run data/generate_data.py first."
        if language_choice == "English"
        else "डेटासेट फ़ाइलें नहीं मिलीं। पहले data/generate_data.py चलाएँ।"
    )
    st.stop()


# Load saved data from disk (not only Streamlit session state).
if "manual_utility_df" not in st.session_state:
    saved_utility = read_saved_csv(MANUAL_UTILITY_PATH, UTILITY_COLUMNS, ["date"])
    if saved_utility.empty:
        default_dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=7)
        saved_utility = pd.DataFrame({
            "date": default_dates,
            "electricity_kwh": [0.0] * 7,
            "water_liters": [0.0] * 7,
            "electricity_bill_inr": [0.0] * 7,
            "water_bill_inr": [0.0] * 7,
        })
    st.session_state["manual_utility_df"] = saved_utility
if "manual_appliance_df" not in st.session_state:
    saved_appliances = read_saved_csv(
        MANUAL_APPLIANCE_PATH, APPLIANCE_COLUMNS, ["date"]
    )
    if saved_appliances.empty:
        saved_appliances = pd.DataFrame({
            "date": [pd.Timestamp.today().normalize()],
            "appliance": [""],
            "rated_power_w": [0.0],
            "hours_used": [0.0],
            "energy_kwh": [0.0],
        })
    st.session_state["manual_appliance_df"] = saved_appliances
if "bill_records_df" not in st.session_state:
    st.session_state["bill_records_df"] = read_saved_csv(
        BILL_RECORDS_PATH, BILL_COLUMNS, ["bill_date"]
    )

if use_manual_data and not st.session_state["manual_utility_df"].empty:
    utility_df = st.session_state["manual_utility_df"].copy()
    appliance_df = st.session_state["manual_appliance_df"].copy()
else:
    utility_df = demo_utility_df.copy()
    appliance_df = demo_appliance_df.copy()


# ---------------- ANALYTICS ----------------
# Calculations are unchanged; the selected mode controls which results
# are displayed in the dashboard.

summary = get_utility_summary(utility_df)
if use_manual_data:
    if not appliance_df.empty:
        appliance_summary = (
            appliance_df.groupby("appliance", as_index=False)["energy_kwh"]
            .sum().rename(columns={"energy_kwh": "total_energy_kwh"})
            .sort_values("total_energy_kwh", ascending=False)
        )
    else:
        appliance_summary = pd.DataFrame(columns=["appliance", "total_energy_kwh"])
else:
    appliance_summary = get_appliance_summary(appliance_df)
anomaly_df = detect_all_anomalies(utility_df)
forecast_df = forecast_utility_consumption(utility_df)
forecast_summary = get_forecast_summary(forecast_df)


# ---------------- NAVIGATION ----------------

pages = [T["data_input"], T["overview"]]

if utility_mode in ("electricity", "both"):
    pages.extend([T["electricity"], T["appliance"]])

if utility_mode in ("water", "both"):
    pages.append(T["water"])

pages.extend([T["anomaly"], T["forecast"], T["auditor"]])

st.sidebar.divider()
st.sidebar.subheader(T["navigation"])

page = st.sidebar.radio(
    T["select_dashboard"],
    pages,
    index=0,
)

st.sidebar.info(
    T["demo_note"] if not use_manual_data else (
        "Using your saved household readings." if language_choice == "English"
        else "आपके द्वारा सहेजी गई घरेलू रीडिंग का उपयोग हो रहा है।"
    )
)


# ---------------- MANUAL DATA INPUT PAGE ----------------

if page == T["data_input"]:
    st.header(T["data_input"])

    st.subheader("Upload Electricity / Water Bill (PDF or Photo) / बिजली-पानी का बिल अपलोड करें")
    st.caption(
        "Upload PDF, JPG, JPEG or PNG. Review and type the bill values below before saving. "
        "Uploaded bills are stored separately from daily meter readings."
        if language_choice == "English"
        else "PDF, JPG, JPEG या PNG अपलोड करें। सेव करने से पहले बिल की जानकारी जांचें और नीचे दर्ज करें। अपलोड किए गए बिल दैनिक मीटर रीडिंग से अलग सेव होंगे।"
    )
    uploaded_bill = st.file_uploader(
        "Choose bill file / बिल फ़ाइल चुनें",
        type=["pdf", "jpg", "jpeg", "png"],
        key="bill_file_uploader",
    )
    if uploaded_bill is not None:
        extracted_text, extraction_status = extract_bill_text(uploaded_bill)
        st.info(extraction_status)
        extracted = parse_bill_fields(extracted_text)
        if extracted_text.strip():
            with st.expander("Extracted bill text (check it) / निकाला गया बिल टेक्स्ट जांचें"):
                st.text(extracted_text[:10000])
            st.caption("OCR suggestions are approximate. Verify every value against the original bill before saving.")
        with st.form("save_bill_record_form"):
            bill_utility = st.selectbox(
                "Bill type / बिल का प्रकार",
                ["Electricity", "Water"],
            )
            bill_date = st.date_input(
                "Bill date / बिल की तारीख",
                value=extracted["bill_date"] or pd.Timestamp.today().date(),
            )
            billing_period = st.text_input(
                "Billing period / बिल अवधि",
                value=extracted["billing_period"],
                placeholder="e.g. 01 Nov 2026 - 30 Nov 2026",
            )
            bill_units = st.number_input(
                "Units (electricity: kWh, water: litres) / यूनिट",
                min_value=0.0, step=1.0, value=float(extracted["units"]),
            )
            bill_amount = st.number_input(
                "Bill amount (₹) / बिल राशि",
                min_value=0.0, step=10.0, value=float(extracted["amount"]),
            )
            save_bill = st.form_submit_button("Save Uploaded Bill / अपलोड किया बिल सेव करें")
        if save_bill:
            safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", Path(uploaded_bill.name).name)
            stored_name = f"{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S_%f')}_{safe_name}"
            stored_path = BILL_UPLOAD_DIR / stored_name
            stored_path.write_bytes(uploaded_bill.getvalue())
            bill_row = {
                "bill_date": pd.Timestamp(bill_date),
                "utility_type": bill_utility,
                "billing_period": billing_period,
                "units": float(bill_units),
                "amount_inr": float(bill_amount),
                "file_name": uploaded_bill.name,
                "saved_file": str(stored_path.relative_to(BASE_DIR)),
            }
            bills = st.session_state["bill_records_df"].copy()
            bills = pd.concat([bills, pd.DataFrame([bill_row])], ignore_index=True)
            bills.to_csv(BILL_RECORDS_PATH, index=False)
            st.session_state["bill_records_df"] = bills
            st.success("Bill and its entered details have been saved." if language_choice == "English" else "बिल और दर्ज की गई जानकारी सेव हो गई है।")

    if not st.session_state["bill_records_df"].empty:
        st.subheader("Saved Bill History / सेव किए गए बिल")
        st.dataframe(
            st.session_state["bill_records_df"].drop(columns=["saved_file"], errors="ignore"),
            width="stretch",
        )

    if language_choice == "English":
        st.write("Enter daily meter readings. Add at least 7 days for more useful anomaly detection and forecasting. Bills are optional; enter 0 if unavailable.")
        st.caption("Electricity is entered in kWh and water in litres. These are meter/bill readings, not real-time appliance measurements.")
    else:
        st.write("दैनिक मीटर रीडिंग दर्ज करें। बेहतर असामान्य खपत पहचान और पूर्वानुमान के लिए कम से कम 7 दिनों का डेटा जोड़ें। बिल वैकल्पिक हैं; उपलब्ध न हों तो 0 रखें।")
        st.caption("बिजली kWh में और पानी लीटर में दर्ज करें। ये मीटर/बिल रीडिंग हैं, रियल-टाइम उपकरण रीडिंग नहीं।")

    with st.form("manual_household_data_form"):
        st.subheader("Daily Utility Readings / दैनिक उपयोगिता रीडिंग")
        edited_utility = st.data_editor(
            st.session_state["manual_utility_df"],
            num_rows="dynamic", width="stretch", key="manual_utility_editor",
            column_config={
                "date": st.column_config.DateColumn("Date", required=True),
                "electricity_kwh": st.column_config.NumberColumn("Electricity (kWh)", min_value=0.0, step=0.1),
                "water_liters": st.column_config.NumberColumn("Water (L)", min_value=0.0, step=1.0),
                "electricity_bill_inr": st.column_config.NumberColumn("Electricity Bill (₹)", min_value=0.0, step=1.0),
                "water_bill_inr": st.column_config.NumberColumn("Water Bill (₹)", min_value=0.0, step=1.0),
            },
        )
        st.subheader("Optional Appliance Readings / वैकल्पिक उपकरण रीडिंग")
        edited_appliances = st.data_editor(
            st.session_state["manual_appliance_df"],
            num_rows="dynamic", width="stretch", key="manual_appliance_editor",
            column_config={
                "date": st.column_config.DateColumn("Date"),
                "appliance": st.column_config.TextColumn("Appliance"),
                "rated_power_w": st.column_config.NumberColumn("Rated Power (W)", min_value=0.0),
                "hours_used": st.column_config.NumberColumn("Hours Used", min_value=0.0, max_value=24.0),
                "energy_kwh": st.column_config.NumberColumn("Energy (kWh)", min_value=0.0),
            },
        )
        save_manual = st.form_submit_button("Save My Data / डेटा सहेजें", type="primary")

    
    if save_manual:

        # -------- SAVE DAILY UTILITY READINGS --------

        cleaned = edited_utility.copy()

        cleaned["date"] = pd.to_datetime(
            cleaned["date"], errors="coerce"
        )

        numeric_cols = [
            "electricity_kwh",
            "water_liters",
            "electricity_bill_inr",
            "water_bill_inr",
        ]

        for col in numeric_cols:
            cleaned[col] = pd.to_numeric(
                cleaned[col], errors="coerce"
            ).fillna(0)

        cleaned = cleaned.dropna(subset=["date"])

        if utility_mode == "electricity":
            valid_rows = cleaned["electricity_kwh"] > 0
        elif utility_mode == "water":
            valid_rows = cleaned["water_liters"] > 0
        else:
            valid_rows = (
                (cleaned["electricity_kwh"] > 0) |
                (cleaned["water_liters"] > 0)
            )

        cleaned = cleaned.loc[valid_rows].sort_values(
            "date"
        ).reset_index(drop=True)

        if len(cleaned) >= 2:
            cleaned.to_csv(MANUAL_UTILITY_PATH, index=False)
            st.session_state["manual_utility_df"] = cleaned

            st.success(
                "Daily utility readings saved!"
            )
        else:
            st.warning(
                "Add at least 2 valid daily utility readings. "
                "Your appliance data can still be saved separately."
            )

        # -------- SAVE APPLIANCE READINGS INDEPENDENTLY --------

        app_df = edited_appliances.copy()

        app_df["date"] = pd.to_datetime(
            app_df["date"], errors="coerce"
        )

        for col in [
            "rated_power_w",
            "hours_used",
            "energy_kwh",
        ]:
            app_df[col] = pd.to_numeric(
                app_df[col], errors="coerce"
            ).fillna(0)

        app_df["appliance"] = (
            app_df["appliance"]
            .fillna("")
            .astype(str)
            .str.strip()
        )

        # Calculate energy automatically if not entered.
        missing_energy = (
            (app_df["energy_kwh"] <= 0) &
            (app_df["rated_power_w"] > 0) &
            (app_df["hours_used"] > 0)
        )

        app_df.loc[missing_energy, "energy_kwh"] = (
            app_df.loc[missing_energy, "rated_power_w"] *
            app_df.loc[missing_energy, "hours_used"] / 1000
        ).round(3)

        app_df = app_df.dropna(subset=["date"])

        app_df = app_df[
            (app_df["appliance"] != "") &
            (app_df["rated_power_w"] > 0) &
            (app_df["hours_used"] > 0) &
            (app_df["energy_kwh"] > 0)
        ].reset_index(drop=True)

        if not app_df.empty:
            app_df.to_csv(
                MANUAL_APPLIANCE_PATH, index=False
            )

            st.session_state["manual_appliance_df"] = app_df

            st.success(
                f"Successfully saved {len(app_df)} appliance records!"
            )
        else:
            st.warning(
                "No valid appliance records found."
            )

        st.session_state["manual_data_saved"] = True


    if use_manual_data and "manual_data_saved" in st.session_state:
        st.info("Your saved readings are available for analysis." if language_choice == "English" else "आपकी सहेजी गई रीडिंग विश्लेषण के लिए उपलब्ध हैं।")

# ---------------- OVERVIEW ----------------

elif page == T["overview"]:
    st.header(T["overview_title"])

    if utility_mode == "both":
        col1, col2, col3 = st.columns(3)
        col1.metric(T["total_electricity"], f"{summary['total_electricity']:,.2f} kWh")
        col2.metric(T["total_water"], f"{summary['total_water']:,.0f} L")
        col3.metric(T["total_bill"], f"₹{summary['total_bill']:,.2f}")

        left, right = st.columns(2)
        with left:
            st.subheader(T["daily_electricity"])
            fig = px.line(
                utility_df, x="date", y="electricity_kwh",
                markers=True, title=T["electricity_over_time"],
                labels={"date": T["date"], "electricity_kwh": T["electricity_units"]},
            )
            st.plotly_chart(fig, width="stretch")
        with right:
            st.subheader(T["daily_water"])
            fig = px.line(
                utility_df, x="date", y="water_liters",
                markers=True, title=T["water_over_time"],
                labels={"date": T["date"], "water_liters": T["water_units"]},
            )
            st.plotly_chart(fig, width="stretch")

    elif utility_mode == "electricity":
        col1, col2 = st.columns(2)
        col1.metric(T["total_electricity"], f"{summary['total_electricity']:,.2f} kWh")
        col2.metric(T["average_daily"], f"{summary['average_electricity']:.2f} kWh")
        fig = px.line(
            utility_df, x="date", y="electricity_kwh",
            markers=True, title=T["electricity_over_time"],
            labels={"date": T["date"], "electricity_kwh": T["electricity_units"]},
        )
        st.plotly_chart(fig, width="stretch")

    else:
        col1, col2 = st.columns(2)
        col1.metric(T["total_water"], f"{summary['total_water']:,.0f} L")
        col2.metric(T["average_daily"], f"{summary['average_water']:.2f} L")
        fig = px.line(
            utility_df, x="date", y="water_liters",
            markers=True, title=T["water_over_time"],
            labels={"date": T["date"], "water_liters": T["water_units"]},
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader(T["recent_records"])
    visible_columns = ["date"]
    if utility_mode in ("electricity", "both"):
        visible_columns += ["electricity_kwh", "electricity_bill_inr"]
    if utility_mode in ("water", "both"):
        visible_columns += ["water_liters", "water_bill_inr"]
    st.dataframe(utility_df[visible_columns].tail(10), width="stretch")


# ---------------- ELECTRICITY ANALYSIS ----------------

elif page == T["electricity"]:
    st.header(T["electricity_title"])

    col1, col2 = st.columns(2)
    col1.metric(T["average_daily"], f"{summary['average_electricity']:.2f} kWh")
    col2.metric(T["maximum_daily"], f"{summary['maximum_electricity']:.2f} kWh")

    fig = px.area(
        utility_df, x="date", y="electricity_kwh",
        title=T["daily_electricity_chart"],
        labels={"date": T["date"], "electricity_kwh": T["electricity_units"]},
    )
    st.plotly_chart(fig, width="stretch")

    st.subheader(T["electricity_bill_history"])
    fig = px.bar(
        utility_df, x="date", y="electricity_bill_inr",
        title=T["daily_electricity_cost"],
        labels={"date": T["date"], "electricity_bill_inr": T["bill_label"]},
    )
    st.plotly_chart(fig, width="stretch")


# ---------------- WATER ANALYSIS ----------------

elif page == T["water"]:
    st.header(T["water_title"])

    col1, col2 = st.columns(2)
    col1.metric(T["average_daily"], f"{summary['average_water']:.2f} L")
    col2.metric(T["maximum_daily"], f"{summary['maximum_water']:.2f} L")

    fig = px.line(
        utility_df, x="date", y="water_liters",
        markers=True, title=T["daily_water_chart"],
        labels={"date": T["date"], "water_liters": T["water_units"]},
    )
    st.plotly_chart(fig, width="stretch")

    fig = px.bar(
        utility_df, x="date", y="water_bill_inr",
        title=T["daily_water_cost"],
        labels={"date": T["date"], "water_bill_inr": T["bill_label"]},
    )
    st.plotly_chart(fig, width="stretch")


# ---------------- APPLIANCE ANALYSIS ----------------

elif page == T["appliance"]:
    st.header(T["appliance_title"])

    fig = px.pie(
        appliance_summary,
        names="appliance",
        values="total_energy_kwh",
        title=T["appliance_pie"],
        hole=0.4,
    )
    st.plotly_chart(fig, width="stretch")

    st.subheader(T["appliance_details"])
    st.dataframe(appliance_summary, width="stretch")

    if not appliance_summary.empty:
        highest = appliance_summary.iloc[0]
        st.info(
            f"{T['highest_appliance']}: "
            f"{highest['appliance']} "
            f"({highest['total_energy_kwh']:.2f} kWh)"
        )


# ---------------- ANOMALY DETECTION ----------------

elif page == T["anomaly"]:
    st.header(T["anomaly_title"])

    electricity_anomalies = int(anomaly_df["electricity_anomaly"].sum())
    water_anomalies = int(anomaly_df["water_anomaly"].sum())

    if utility_mode == "both":
        col1, col2, col3 = st.columns(3)
        col1.metric(T["electricity_anomalies"], electricity_anomalies)
        col2.metric(T["water_anomalies"], water_anomalies)
        col3.metric(T["unusual_days"], int(anomaly_df["overall_anomaly"].sum()))
    elif utility_mode == "electricity":
        col1, col2 = st.columns(2)
        col1.metric(T["electricity_anomalies"], electricity_anomalies)
        col2.metric(T["unusual_days"], int(anomaly_df["electricity_anomaly"].sum()))
    else:
        col1, col2 = st.columns(2)
        col1.metric(T["water_anomalies"], water_anomalies)
        col2.metric(T["unusual_days"], int(anomaly_df["water_anomaly"].sum()))

    if utility_mode in ("electricity", "both"):
        fig = px.scatter(
            anomaly_df, x="date", y="electricity_kwh",
            color="electricity_status", title=T["electricity_anomaly_chart"],
            labels={"date": T["date"], "electricity_kwh": T["electricity_units"],
                    "electricity_status": T["electricity_status"]},
        )
        st.plotly_chart(fig, width="stretch")

    if utility_mode in ("water", "both"):
        fig = px.scatter(
            anomaly_df, x="date", y="water_liters",
            color="water_status", title=T["water_anomaly_chart"],
            labels={"date": T["date"], "water_liters": T["water_units"],
                    "water_status": T["water_status"]},
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader(T["unusual_records"])
    if utility_mode == "both":
        unusual_records = anomaly_df[anomaly_df["overall_anomaly"]]
        columns = ["date", "electricity_kwh", "water_liters",
                   "electricity_status", "water_status"]
    elif utility_mode == "electricity":
        unusual_records = anomaly_df[anomaly_df["electricity_anomaly"]]
        columns = ["date", "electricity_kwh", "electricity_status"]
    else:
        unusual_records = anomaly_df[anomaly_df["water_anomaly"]]
        columns = ["date", "water_liters", "water_status"]

    if unusual_records.empty:
        st.success(T["no_unusual"])
    else:
        st.dataframe(unusual_records[columns], width="stretch")

    st.warning(T["anomaly_warning"])


# ---------------- FORECASTING ----------------

elif page == T["forecast"]:
    st.header(T["forecast_title"])

    if utility_mode == "both":
        col1, col2, col3 = st.columns(3)
        col1.metric(
            T["predicted_electricity"],
            f"{forecast_summary['total_predicted_electricity']:.2f} kWh",
        )
        col2.metric(
            T["predicted_water"],
            f"{forecast_summary['total_predicted_water']:.2f} L",
        )
        col3.metric(
            T["predicted_bill"],
            f"₹{forecast_summary['total_predicted_bill']:,.2f}",
        )
    elif utility_mode == "electricity":
        st.metric(
            T["predicted_electricity"],
            f"{forecast_summary['total_predicted_electricity']:.2f} kWh",
        )
    else:
        st.metric(
            T["predicted_water"],
            f"{forecast_summary['total_predicted_water']:.2f} L",
        )

    if utility_mode in ("electricity", "both"):
        st.subheader(T["forecast_electricity"])
        fig = px.line(
            forecast_df, x="date", y="predicted_electricity_kwh",
            markers=True, title=T["electricity_forecast_chart"],
            labels={"date": T["date"],
                    "predicted_electricity_kwh": T["electricity_units"]},
        )
        st.plotly_chart(fig, width="stretch")

    if utility_mode in ("water", "both"):
        st.subheader(T["forecast_water"])
        fig = px.line(
            forecast_df, x="date", y="predicted_water_liters",
            markers=True, title=T["water_forecast_chart"],
            labels={"date": T["date"],
                    "predicted_water_liters": T["water_units"]},
        )
        st.plotly_chart(fig, width="stretch")

    st.subheader(T["forecast_details"])
    forecast_columns = ["date"]
    if utility_mode in ("electricity", "both"):
        forecast_columns.append("predicted_electricity_kwh")
    if utility_mode in ("water", "both"):
        forecast_columns.append("predicted_water_liters")
    if utility_mode == "both":
        forecast_columns.append("predicted_total_bill")
    available_columns = [c for c in forecast_columns if c in forecast_df.columns]
    st.dataframe(forecast_df[available_columns], width="stretch")
    st.caption(T["forecast_note"])


# ---------------- AI ENERGY AUDITOR ----------------

elif page == T["auditor"]:
    st.header(T["auditor_title"])
    st.write(T["auditor_description"])

    anomaly_summary = {
        "electricity_anomalies": electricity_anomalies if "electricity_anomalies" in locals()
        else int(anomaly_df["electricity_anomaly"].sum()),
        "water_anomalies": water_anomalies if "water_anomalies" in locals()
        else int(anomaly_df["water_anomaly"].sum()),
        "overall_unusual_days": int(anomaly_df["overall_anomaly"].sum()),
    }

    st.subheader(T["audit_input"])
    if utility_mode == "both":
        col1, col2, col3 = st.columns(3)
        col1.metric(T["electricity_anomalies"], anomaly_summary["electricity_anomalies"])
        col2.metric(T["water_anomalies"], anomaly_summary["water_anomalies"])
        col3.metric(T["unusual_days"], anomaly_summary["overall_unusual_days"])
    elif utility_mode == "electricity":
        st.metric(T["electricity_anomalies"], anomaly_summary["electricity_anomalies"])
    else:
        st.metric(T["water_anomalies"], anomaly_summary["water_anomalies"])

    st.divider()

    if st.button(T["generate_audit"], type="primary"):
        with st.spinner(T["audit_spinner"]):
            try:
                audit_report = run_energy_audit(
    utility_summary=summary,
    appliance_summary=appliance_summary,
    anomaly_summary=anomaly_summary,
    forecast_summary=forecast_summary,
    language=language_choice,
    utility_mode=utility_mode,
    data_source=(
        "My Household Data" if use_manual_data else "Demo Data"
    ),
)
                st.session_state["audit_report"] = audit_report
                st.session_state["audit_report_mode"] = utility_mode
                st.session_state["audit_report_language"] = language_choice
            except Exception as error:
                st.error(f"{T['audit_error']}: {error}")

    if (
        "audit_report" in st.session_state
        and st.session_state.get("audit_report_mode") == utility_mode
        and st.session_state.get("audit_report_language") == language_choice
    ):
        st.subheader(T["audit_report"])
        st.markdown(st.session_state["audit_report"])
        st.download_button(
            label=T["download_report"],
            data=st.session_state["audit_report"],
            file_name="household_energy_audit.txt",
            mime="text/plain",
        )

    st.caption(T["language_note"])
