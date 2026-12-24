# ============================================================
# CHURNIQ - SMART CUSTOMER CHURN PREDICTOR
# COMPLETE STREAMLIT APPLICATION (FIXED & ALIGNED)
# ============================================================

import ast
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Intelligence",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. PROJECT PATHS
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "CCP_Data" / "02_Processed"

DEPLOYMENT_FILE = DATA / "Deployment" / "customer_churn_deployment.pkl"
CUSTOMER_FILE = DATA / "Customer_Retention_Recommendations.csv"
ORACLE_FILE = DATA / "Oracle_Combined_Customer_Data.csv"
SHAP_FILE = DATA / "all_customer_shap_values_with_ids.csv"
IMPORTANCE_FILE = DATA / "shap_feature_importance.csv"
MODEL_FILE = DATA / "model_evaluation_results.csv"
ACTION_FILE = DATA / "Retention_Recommendation_Frequency.csv"
SHAP_PLOT_FILE = DATA / "shap_summary_plot.png"


# ============================================================
# 3. CUSTOM CSS (CLEAN, NO MONKEYPATCH)
# ============================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0B1120;
    color: #E5EAF3;
}

[data-testid="stSidebar"] {
    background: #101A2D;
    border-right: 1px solid #263851;
}

[data-testid="stSidebar"] * {
    color: #DCE6F5;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: #0B1120;
}

.hero {
    background: linear-gradient(120deg, #14243C, #123B47);
    border: 1px solid #285566;
    border-radius: 22px;
    padding: 36px 40px;
    margin-bottom: 24px;
}

.hero-kicker {
    color: #55D7C8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 800;
    line-height: 1.2;
    margin: 0 0 14px 0;
}

.hero p {
    color: #C0D0DF;
    font-size: 15px;
    line-height: 1.75;
    margin: 0;
}

.hero-badge {
    display: inline-block;
    background: #1B4650;
    border: 1px solid #367B7D;
    color: #76E5D6;
    padding: 8px 16px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.8px;
    margin-top: 18px;
}

.section-title {
    color: #F1F5FB;
    font-size: 22px;
    font-weight: 700;
    margin: 24px 0 6px 0;
}

.feature-card, .info-card {
    background: #121E32;
    border: 1px solid #263851;
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: 14px;
    height: 100%;
}

.feature-kicker {
    color: #55D7C8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 6px;
}

.feature-card h3, .info-card h3 {
    color: #55D7C8;
    font-size: 18px;
    margin: 0 0 8px 0;
}

.feature-card p, .info-card p {
    color: #B1C0D2;
    font-size: 14px;
    line-height: 1.65;
    margin: 0;
}

.step-row {
    background: #121E32;
    border: 1px solid #263851;
    border-radius: 12px;
    padding: 13px 20px;
    margin-bottom: 10px;
    color: #E5EAF3;
    font-size: 14px;
}

.step-num {
    color: #55D7C8;
    font-weight: 700;
    margin-right: 14px;
}

.sidebar-brand {
    padding: 12px 6px 16px 6px;
}

.sidebar-kicker {
    font-size: 11px;
    color: #55D7C8;
    letter-spacing: 2px;
    font-weight: 700;
}

.sidebar-title {
    font-size: 28px;
    font-weight: 800;
    color: #FFFFFF;
    margin-top: 6px;
}

.sidebar-sub {
    font-size: 12px;
    color: #91A3B9;
    margin-top: 2px;
}

.sidebar-meta {
    font-size: 12px;
    line-height: 1.85;
    color: #91A3B9;
}

.sidebar-meta b {
    color: #55D7C8;
}

.footer {
    color: #8193AA;
    text-align: center;
    font-size: 12px;
    line-height: 1.7;
    margin-top: 42px;
    padding-top: 20px;
    border-top: 1px solid #263851;
}

div[data-testid="stMetric"] {
    background: #121E32;
    border: 1px solid #263851;
    padding: 16px 18px;
    border-radius: 14px;
}

div[data-testid="stMetricValue"] {
    color: #55D7C8;
}

.stButton button, .stDownloadButton button, div[data-testid="stFormSubmitButton"] button {
    background: #167D78;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover, .stDownloadButton button:hover, div[data-testid="stFormSubmitButton"] button:hover {
    background: #20A99A;
    color: #FFFFFF;
}
</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# 4. DATA LOADING
# ============================================================

@st.cache_data
def load_csv(path: Path):
    if not path.exists():
        return None
    try:
        return pd.read_csv(path)
    except Exception as error:
        st.warning(f"Could not load {path.name}: {error}")
        return None


@st.cache_resource
def load_model():
    if not DEPLOYMENT_FILE.exists():
        return None
    try:
        return joblib.load(DEPLOYMENT_FILE)
    except Exception as error:
        st.error(f"Could not load deployment model: {error}")
        return None


customers = load_csv(CUSTOMER_FILE)
oracle_data = load_csv(ORACLE_FILE)
shap_data = load_csv(SHAP_FILE)
shap_importance = load_csv(IMPORTANCE_FILE)
model_results = load_csv(MODEL_FILE)
retention_actions = load_csv(ACTION_FILE)
deployment = load_model()


# ============================================================
# 5. HELPER FUNCTIONS
# ============================================================

def render_plotly(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(18,30,50,0.65)",
        font=dict(color="#E5EAF3"),
        margin=dict(t=48, b=36, l=24, r=24),
    )
    try:
        st.plotly_chart(fig, width="stretch")
    except TypeError:
        st.plotly_chart(fig, use_container_width=True)


def render_df(df: pd.DataFrame):
    try:
        st.dataframe(df, width="stretch", hide_index=True)
    except TypeError:
        st.dataframe(df, use_container_width=True, hide_index=True)


def parse_list(value):
    if isinstance(value, list):
        return value
    if value is None:
        return []
    if isinstance(value, str):
        try:
            result = ast.literal_eval(value)
            if isinstance(result, list):
                return result
        except (ValueError, SyntaxError):
            pass
        return [value.strip()] if value.strip() else []
    try:
        if pd.isna(value):
            return []
    except (TypeError, ValueError):
        pass
    return []


def get_risk(probability: float) -> str:
    if probability < 0.30:
        return "Low"
    if probability < 0.60:
        return "Medium"
    return "High"


def footer(page_name: str):
    st.markdown(
        f"""
<div class="footer">
    <strong>🔷 ChurnIQ</strong> | {page_name}<br>
    Smart Customer Churn Predictor &amp; AI Retention Copilot<br>
    Built with Python · Machine Learning · SHAP · Oracle SQL · Power BI · Streamlit
</div>
""",
        unsafe_allow_html=True,
    )


def show_missing_file(message: str):
    st.error(message)


def normalize_title_series(series: pd.Series) -> pd.Series:
    return series.astype(str).str.strip().str.title()


# ============================================================
# 6. CUSTOMER FEATURE ENGINEERING
# ============================================================

def create_customer_features(customer: pd.Series) -> pd.Series:
    row = customer.copy()

    tenure = float(pd.to_numeric(row.get("tenure", 0), errors="coerce") or 0.0)
    monthly_charges = float(
        pd.to_numeric(row.get("MonthlyCharges", 0), errors="coerce") or 0.0
    )

    row["TenureGroup"] = str(
        pd.cut(
            [tenure],
            bins=[-1, 12, 24, 48, 72],
            labels=["New", "Medium", "Long-term", "Loyal"],
        )[0]
    )

    row["MonthlyChargesCategory"] = str(
        pd.cut(
            [monthly_charges],
            bins=[0, 40, 70, 100, np.inf],
            labels=["Low", "Medium", "High", "Very High"],
            include_lowest=True,
        )[0]
    )

    service_columns = [
        "PhoneService",
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]

    row["ServiceCount"] = sum(
        1 for col in service_columns if str(row.get(col, "No")) == "Yes"
    )
    row["IsMonthToMonth"] = int(row.get("Contract") == "Month-to-month")
    row["IsElectronicCheck"] = int(row.get("PaymentMethod") == "Electronic check")
    row["HasInternetService"] = int(row.get("InternetService") != "No")

    return row


# ============================================================
# 7. RETENTION RECOMMENDATION ENGINE
# ============================================================

def get_recommendations(row: pd.Series, risk: str) -> list[str]:
    recommendations = []

    if risk == "High":
        recommendations.extend(
            ["Immediate retention follow-up.", "Proactive engagement call."]
        )
    elif risk == "Medium":
        recommendations.append("Proactive engagement call.")
    else:
        recommendations.append("Continue regular customer engagement.")

    if row.get("Contract") == "Month-to-month":
        recommendations.append("Offer annual contract upgrade.")
    if float(pd.to_numeric(row.get("tenure", 0), errors="coerce") or 0.0) <= 12:
        recommendations.append("Provide onboarding support.")
    if row.get("PaymentMethod") == "Electronic check":
        recommendations.append("Encourage convenient automatic payment options.")
    if float(pd.to_numeric(row.get("MonthlyCharges", 0), errors="coerce") or 0.0) >= 70:
        recommendations.append("Review service usage and pricing.")
    if row.get("TechSupport") == "No":
        recommendations.append("Offer technical support assistance.")
    if row.get("OnlineSecurity") == "No":
        recommendations.append("Introduce available online security services.")

    return recommendations


# ============================================================
# 8. SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:
    st.markdown(
        """
<div class="sidebar-brand">
    <div class="sidebar-kicker">CUSTOMER INTELLIGENCE</div>
    <div class="sidebar-title">🔷 ChurnIQ</div>
    <div class="sidebar-sub">AI Retention Platform</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()
    st.caption("NAVIGATION")

    page = st.radio(
        "Navigate",
        [
            "Home",
            "Project Overview",
            "Executive Dashboard",
            "Customer Explorer",
            "Predict New Customer",
            "Explainable AI",
            "Retention Intelligence",
            "Model Performance",
            "Oracle Insights",
        ],
        label_visibility="collapsed",
        key="main_navigation",
    )

    st.divider()

    st.markdown(
        """
<div class="sidebar-meta">
    <b>PROJECT</b><br>
    Smart Customer Churn Predictor<br><br>
    <b>TECHNOLOGY</b><br>
    Python · Machine Learning<br>
    Oracle SQL · Power BI · Streamlit
</div>
""",
        unsafe_allow_html=True,
    )


# ============================================================
# 9. HOME PAGE
# ============================================================

if page == "Home":
    st.markdown(
        """
<div class="hero">
    <div class="hero-kicker">INTELLIGENT CUSTOMER RETENTION</div>
    <h1>
        Predict Churn.<br>
        Understand Customers.<br>
        <span style="color:#55D7C8;">Retain with Intelligence.</span>
    </h1>
    <p>
        An AI-powered customer intelligence platform designed to identify potential
        churn, understand customer behaviour, and support smarter retention decisions.
    </p>
    <div class="hero-badge">
        MACHINE LEARNING | EXPLAINABLE AI | RETENTION ANALYTICS
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">Platform Capabilities</div>', unsafe_allow_html=True)
    st.caption("An integrated workflow for data-driven customer retention.")

    features = [
        ("01", "Churn Prediction", "Identify customers who may discontinue their subscription using a trained machine learning model."),
        ("02", "Explainable AI", "Understand the factors influencing individual customer churn predictions using SHAP."),
        ("03", "Retention Intelligence", "Explore customer-specific retention recommendations and prioritize high-risk customers."),
        ("04", "Customer Analytics", "Explore customer behaviour, churn patterns, and retention priorities."),
        ("05", "Model Evaluation", "Compare machine learning models using multiple performance metrics."),
        ("06", "Data Integration", "Bring together Python, Oracle SQL, and Power BI analytical workflows."),
    ]

    for start in range(0, len(features), 3):
        columns = st.columns(3)
        for column, (num, title, desc) in zip(columns, features[start : start + 3]):
            with column:
                st.markdown(
                    f"""
<div class="feature-card">
    <div class="feature-kicker">MODULE / {num}</div>
    <h3>{title}</h3>
    <p>{desc}</p>
</div>
""",
                    unsafe_allow_html=True,
                )

    st.markdown('<div class="section-title">How the Platform Works</div>', unsafe_allow_html=True)

    workflow = [
        "Customer Data Processing",
        "Machine Learning Prediction",
        "Churn Risk Classification",
        "Explainable AI Analysis",
        "Personalized Retention Recommendations",
        "Business Intelligence and Reporting",
    ]

    for number, step in enumerate(workflow, 1):
        st.markdown(
            f'<div class="step-row"><span class="step-num">{number:02d}</span>{step}</div>',
            unsafe_allow_html=True,
        )

    footer("Home")


# ============================================================
# 10. PROJECT OVERVIEW
# ============================================================

elif page == "Project Overview":
    st.title("📘 Project Overview")

    st.markdown(
        """
<div class="hero">
    <div class="hero-kicker">PROJECT PURPOSE</div>
    <h1>
        Smart Customer Churn Predictor
        <span style="color:#55D7C8;">&amp; AI Retention Copilot</span>
    </h1>
    <p>
        ChurnIQ combines customer analytics, machine learning, explainable predictions,
        and retention strategies in one integrated platform.
    </p>
</div>
""",
        unsafe_allow_html=True,
    )

    st.subheader("Business Problem")
    st.write(
        "Customer churn can reduce recurring revenue and increase customer acquisition costs. "
        "Businesses need to identify customers who may leave, understand the factors associated "
        "with churn, and take appropriate retention actions."
    )

    st.divider()
    st.subheader("Project Objectives")

    objectives = [
        "Analyze customer demographics and subscription behaviour.",
        "Identify important factors associated with customer churn.",
        "Develop and evaluate machine learning models.",
        "Predict customer churn probability.",
        "Explain predictions using SHAP.",
        "Generate actionable retention recommendations.",
        "Integrate customer analysis with Oracle Database.",
        "Present insights through Power BI and Streamlit.",
    ]
    for obj in objectives:
        st.markdown(f"- {obj}")

    st.divider()
    st.subheader("Technology Stack")

    technologies = {
        "Programming": "Python",
        "Data Analysis": "Pandas, NumPy",
        "Visualization": "Matplotlib, Seaborn, Plotly",
        "Machine Learning": "Scikit-learn, XGBoost",
        "Explainable AI": "SHAP",
        "Database": "Oracle Database",
        "Business Intelligence": "Power BI",
        "Application Development": "Streamlit",
    }

    col1, col2 = st.columns(2)
    for index, (category, technology) in enumerate(technologies.items()):
        with (col1 if index % 2 == 0 else col2):
            st.markdown(
                f"""
<div class="info-card">
    <h3>{category}</h3>
    <p>{technology}</p>
</div>
""",
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("Project Workflow")

    workflow = [
        "Data Collection and Understanding",
        "Data Cleaning and Exploratory Data Analysis",
        "Feature Engineering",
        "Machine Learning Preparation",
        "Model Development and Evaluation",
        "Explainable AI Analysis",
        "Retention Recommendation Engine",
        "Oracle Database Integration",
        "Power BI Dashboard",
        "Streamlit Application",
    ]
    for number, step in enumerate(workflow, 1):
        st.markdown(f"**{number:02d}.** {step}")

    footer("Project Overview")


# ============================================================
# 11. EXECUTIVE DASHBOARD
# ============================================================

elif page == "Executive Dashboard":
    st.title("📊 Executive Dashboard")
    st.caption("Customer churn and retention performance overview")

    if customers is None:
        show_missing_file("Customer dataset not found. Check the processed data folder.")
    else:
        df = customers.copy()
        required = ["Churn", "Predicted_Churn", "Churn_Risk_Category", "Retention_Priority"]
        missing = [c for c in required if c not in df.columns]

        if missing:
            st.error(f"Missing required columns: {missing}")
        else:
            df["_risk_norm"] = normalize_title_series(df["Churn_Risk_Category"])
            df["_prio_norm"] = normalize_title_series(df["Retention_Priority"])

            total = len(df)
            actual_churn = df["Churn"].astype(str).str.strip().str.lower().eq("yes").sum()
            actual_stay = total - actual_churn
            predicted_churn = pd.to_numeric(df["Predicted_Churn"], errors="coerce").eq(1).sum()
            high_risk = df["_risk_norm"].eq("High").sum()

            st.subheader("Key Performance Indicators")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Total Customers", f"{total:,}")
            c2.metric("Actual Churn", f"{actual_churn:,}")
            c3.metric("Predicted Churn", f"{predicted_churn:,}")
            c4.metric("High-Risk Customers", f"{high_risk:,}")

            st.divider()
            st.subheader("Customer Churn Risk Distribution")

            risk_counts = (
                df["_risk_norm"]
                .value_counts()
                .reindex(["Low", "Medium", "High"], fill_value=0)
                .rename_axis("Risk Category")
                .reset_index(name="Customers")
            )

            col1, col2 = st.columns(2)
            with col1:
                fig = px.pie(
                    risk_counts,
                    names="Risk Category",
                    values="Customers",
                    hole=0.55,
                    title="Churn Risk Distribution",
                )
                render_plotly(fig)

            with col2:
                actual_data = pd.DataFrame(
                    {
                        "Customer Status": ["Stayed", "Churned"],
                        "Customers": [actual_stay, actual_churn],
                    }
                )
                fig = px.bar(
                    actual_data,
                    x="Customer Status",
                    y="Customers",
                    color="Customer Status",
                    text_auto=True,
                    title="Actual Churn vs Stay",
                )
                render_plotly(fig)

            st.divider()
            st.subheader("Retention Priority Distribution")

            priority_counts = (
                df["_prio_norm"]
                .value_counts()
                .reindex(["Normal", "High", "Critical"], fill_value=0)
                .rename_axis("Retention Priority")
                .reset_index(name="Customers")
            )
            fig = px.bar(
                priority_counts,
                x="Retention Priority",
                y="Customers",
                color="Retention Priority",
                text_auto=True,
                title="Customer Retention Priority",
            )
            render_plotly(fig)

            st.divider()
            st.subheader("Customer Data Preview")

            preview = [
                "customerID",
                "Churn",
                "Predicted_Churn",
                "Churn_Risk_Category",
                "Retention_Priority",
            ]
            available = [c for c in preview if c in df.columns]
            render_df(df[available].head(10))

            st.caption(
                "These metrics represent the saved customer analysis dataset. "
                "They are not live predictions from the deployed model."
            )

    footer("Executive Dashboard")


# ============================================================
# 12. CUSTOMER EXPLORER
# ============================================================

elif page == "Customer Explorer":
    st.title("👥 Customer Explorer")
    st.caption("Search, filter, and explore individual customer churn information.")

    if customers is None:
        show_missing_file("Customer dataset not found.")
    else:
        df = customers.copy()
        needed = ["customerID", "Churn_Risk_Category", "Retention_Priority"]
        missing = [c for c in needed if c not in df.columns]

        if missing:
            st.error(f"Missing required columns: {missing}")
        else:
            df["_risk_norm"] = normalize_title_series(df["Churn_Risk_Category"])
            df["_prio_norm"] = normalize_title_series(df["Retention_Priority"])

            st.subheader("Search and Filter Customers")
            col1, col2, col3 = st.columns(3)

            with col1:
                search_id = st.text_input("Search Customer ID", placeholder="Enter customer ID")
            with col2:
                risk_options = ["All"] + sorted(df["_risk_norm"].dropna().unique())
                selected_risk = st.selectbox("Churn Risk", risk_options)
            with col3:
                priority_options = ["All"] + sorted(df["_prio_norm"].dropna().unique())
                selected_priority = st.selectbox("Retention Priority", priority_options)

            filtered = df.copy()
            if search_id.strip():
                filtered = filtered[
                    filtered["customerID"].astype(str).str.contains(search_id.strip(), case=False, na=False)
                ]
            if selected_risk != "All":
                filtered = filtered[filtered["_risk_norm"] == selected_risk]
            if selected_priority != "All":
                filtered = filtered[filtered["_prio_norm"] == selected_priority]

            st.divider()
            st.subheader("Customer Records")
            st.metric("Matching Customers", f"{len(filtered):,}")

            display_columns = [
                "customerID",
                "gender",
                "tenure",
                "Contract",
                "MonthlyCharges",
                "Churn",
                "Churn_Probability_Percent",
                "Churn_Risk_Category",
                "Retention_Priority",
            ]
            available = [c for c in display_columns if c in filtered.columns]
            render_df(filtered[available])

            export_cols = [c for c in filtered.columns if not c.startswith("_")]
            st.download_button(
                "⬇️ Download Filtered Customer Data",
                data=filtered[export_cols].to_csv(index=False).encode("utf-8"),
                file_name="ChurnIQ_Filtered_Customers.csv",
                mime="text/csv",
            )

            st.divider()
            st.subheader("Individual Customer Details")

            if filtered.empty:
                st.warning("No customers found for the selected filters.")
            else:
                customer_ids = filtered["customerID"].dropna().astype(str).tolist()
                selected_customer = st.selectbox("Select Customer ID", customer_ids, key="explorer_customer")
                customer_row = filtered[filtered["customerID"].astype(str) == selected_customer].iloc[0]

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Churn Status", str(customer_row.get("Churn", "N/A")))
                prob_val = customer_row.get("Churn_Probability_Percent", None)
                col2.metric("Churn Probability", "N/A" if pd.isna(prob_val) else f"{prob_val}%")
                col3.metric("Risk Category", str(customer_row.get("Churn_Risk_Category", "N/A")))
                col4.metric("Retention Priority", str(customer_row.get("Retention_Priority", "N/A")))

                st.markdown("### Customer Information")
                information_columns = [
                    "gender",
                    "tenure",
                    "Contract",
                    "MonthlyCharges",
                    "PaymentMethod",
                    "TechSupport",
                    "OnlineSecurity",
                ]
                available_info = [c for c in information_columns if c in customer_row.index]
                info_df = pd.DataFrame(
                    {
                        "Attribute": available_info,
                        "Value": [str(customer_row[c]) for c in available_info],
                    }
                )
                render_df(info_df)

                st.markdown("### Churn Reasons")
                reasons = parse_list(customer_row.get("Churn_Reasons", []))
                if reasons:
                    for reason in reasons:
                        st.markdown(f"- {reason}")
                else:
                    st.info("No saved churn reasons available.")

                st.markdown("### Retention Recommendations")
                recommendations = parse_list(customer_row.get("Retention_Recommendations", []))
                if recommendations:
                    for rec in recommendations:
                        st.markdown(f"- {rec}")
                else:
                    st.info("No saved retention recommendations available.")

    footer("Customer Explorer")


# ============================================================
# 13. PREDICT NEW CUSTOMER
# ============================================================

elif page == "Predict New Customer":
    st.title("🔮 Predict New Customer Churn")
    st.caption("Estimate churn probability using the deployed Random Forest model.")
    st.info(
        "This page uses the saved deployment model and its fitted preprocessor. "
        "It does not retrain the model."
    )

    st.divider()
    st.subheader("Enter Customer Details")

    with st.form("customer_prediction_form"):
        st.markdown("### 1. Customer Information")
        col1, col2, col3 = st.columns(3)
        with col1:
            gender = st.selectbox("Gender", ["Female", "Male"])
        with col2:
            senior_citizen = st.selectbox(
                "Senior Citizen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No"
            )
        with col3:
            partner = st.selectbox("Partner", ["Yes", "No"])

        col1, col2 = st.columns(2)
        with col1:
            dependents = st.selectbox("Dependents", ["Yes", "No"])
        with col2:
            tenure = st.number_input("Tenure (Months)", 0, 72, 12, step=1)

        st.markdown("### 2. Services Information")
        col1, col2, col3 = st.columns(3)
        with col1:
            phone_service = st.selectbox("Phone Service", ["Yes", "No"])
            multiple_lines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
            internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
        with col2:
            online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
            online_backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
            device_protection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
        with col3:
            tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
            streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
            streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])

        st.markdown("### 3. Contract and Payment Information")
        col1, col2 = st.columns(2)
        with col1:
            contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
            paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
        with col2:
            payment_method = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)",
                ],
            )
            monthly_charges = st.number_input("Monthly Charges", 0.0, 2000.0, 70.0, step=1.0)

        total_charges = st.number_input("Total Charges", 0.0, 100000.0, 840.0, step=10.0)
        submitted = st.form_submit_button("🚀 Predict Customer Churn", width="stretch")

    if submitted:
        if deployment is None:
            st.error("Deployment model not found. Check the Deployment folder.")
        else:
            try:
                customer_input = pd.DataFrame(
                    [
                        {
                            "gender": gender,
                            "SeniorCitizen": senior_citizen,
                            "Partner": partner,
                            "Dependents": dependents,
                            "tenure": tenure,
                            "PhoneService": phone_service,
                            "MultipleLines": multiple_lines,
                            "InternetService": internet_service,
                            "OnlineSecurity": online_security,
                            "OnlineBackup": online_backup,
                            "DeviceProtection": device_protection,
                            "TechSupport": tech_support,
                            "StreamingTV": streaming_tv,
                            "StreamingMovies": streaming_movies,
                            "Contract": contract,
                            "PaperlessBilling": paperless_billing,
                            "PaymentMethod": payment_method,
                            "MonthlyCharges": monthly_charges,
                            "TotalCharges": total_charges,
                        }
                    ]
                )

                engineered = create_customer_features(customer_input.iloc[0])
                prediction_input = pd.DataFrame([engineered])

                preprocessor = deployment["preprocessor"]
                model = deployment["model"]

                if hasattr(preprocessor, "feature_names_in_"):
                    expected_features = list(preprocessor.feature_names_in_)
                else:
                    expected_features = list(deployment.get("feature_names", []))

                missing_features = [
                    c for c in expected_features if c not in prediction_input.columns
                ]
                if missing_features:
                    raise ValueError(
                        f"Missing features expected by deployment model: {missing_features}"
                    )

                prediction_input = prediction_input[expected_features]
                transformed = preprocessor.transform(prediction_input)
                prediction = model.predict(transformed)[0]
                probabilities = model.predict_proba(transformed)[0]
                classes = list(model.classes_)

                if 1 not in classes:
                    raise ValueError("The deployed model does not contain churn class 1.")

                churn_probability = float(probabilities[classes.index(1)])
                stay_probability = 1.0 - churn_probability
                risk = get_risk(churn_probability)

                st.divider()
                st.subheader("Prediction Results")
                c1, c2, c3 = st.columns(3)
                c1.metric("Churn Probability", f"{churn_probability * 100:.2f}%")
                c2.metric("Stay Probability", f"{stay_probability * 100:.2f}%")
                c3.metric("Churn Risk", risk)

                if prediction == 1:
                    st.error("The model predicts that this customer is likely to churn.")
                else:
                    st.success("The model predicts that this customer is likely to stay.")

                probability_data = pd.DataFrame(
                    {
                        "Customer Status": ["Churn", "Stay"],
                        "Probability": [churn_probability * 100, stay_probability * 100],
                    }
                )
                fig = px.bar(
                    probability_data,
                    x="Customer Status",
                    y="Probability",
                    color="Customer Status",
                    text_auto=".2f",
                    title="Customer Churn Probability",
                )
                fig.update_layout(yaxis_title="Probability (%)", xaxis_title="", yaxis_range=[0, 100])
                render_plotly(fig)

                st.subheader("Recommended Retention Actions")
                for rec in get_recommendations(engineered, risk):
                    st.markdown(f"- {rec}")

                st.caption(
                    "Predictions use the deployed Random Forest model. "
                    "Retention recommendations are rule-based suggestions."
                )
            except Exception as error:
                st.error(f"Prediction could not be completed: {error}")

    footer("New Customer Prediction")


# ============================================================
# 14. EXPLAINABLE AI
# ============================================================

elif page == "Explainable AI":
    st.title("🧠 Explainable AI")
    st.caption("Understand the factors influencing customer churn predictions using SHAP.")

    if shap_importance is None:
        st.error("SHAP feature importance file not found.")
    else:
        importance_df = shap_importance.copy()
        required = ["Feature", "Mean_SHAP_Value"]
        missing = [c for c in required if c not in importance_df.columns]

        if missing:
            st.error(f"SHAP importance file is missing columns: {missing}")
        else:
            importance_df["Mean_SHAP_Value"] = pd.to_numeric(
                importance_df["Mean_SHAP_Value"], errors="coerce"
            )
            importance_df = importance_df.dropna(subset=["Mean_SHAP_Value"]).sort_values(
                "Mean_SHAP_Value", ascending=False
            )

            st.subheader("Global Feature Importance")
            st.write(
                "Global feature importance shows which features have the greatest "
                "average impact on model predictions across the analyzed customers."
            )

            if not importance_df.empty:
                maximum = min(30, len(importance_df))
                minimum = min(5, maximum)
                default = min(15, maximum)
                top_n = st.slider("Select Number of Features", minimum, maximum, default)

                top_features = importance_df.head(top_n)
                fig = px.bar(
                    top_features.sort_values("Mean_SHAP_Value", ascending=True),
                    x="Mean_SHAP_Value",
                    y="Feature",
                    orientation="h",
                    title=f"Top {top_n} SHAP Features",
                    text_auto=".4f",
                )
                fig.update_layout(
                    xaxis_title="Mean Absolute SHAP Value",
                    yaxis_title="Feature",
                    height=max(450, top_n * 28),
                )
                render_plotly(fig)

            st.divider()
            st.subheader("SHAP Summary Plot")
            if SHAP_PLOT_FILE.exists():
                try:
                    st.image(
                        str(SHAP_PLOT_FILE),
                        caption="SHAP Summary Plot from Model Analysis",
                        width="stretch",
                    )
                except TypeError:
                    st.image(
                        str(SHAP_PLOT_FILE),
                        caption="SHAP Summary Plot from Model Analysis",
                        use_container_width=True,
                    )
            else:
                st.info("SHAP summary plot image was not found.")

            st.divider()
            st.subheader("Individual Customer Explanation")

            if shap_data is None or customers is None:
                st.warning("Customer SHAP data or customer dataset is not available.")
            elif "customerID" not in shap_data.columns:
                st.error("customerID column is missing from SHAP data.")
            else:
                customer_ids = shap_data["customerID"].dropna().astype(str).tolist()
                if not customer_ids:
                    st.warning("No customer IDs found in SHAP data.")
                else:
                    selected_customer = st.selectbox(
                        "Select Customer for SHAP Explanation",
                        customer_ids,
                        key="shap_customer",
                    )
                    customer_shap = shap_data[shap_data["customerID"].astype(str) == selected_customer]

                    if not customer_shap.empty:
                        shap_row = customer_shap.iloc[0]
                        customer_info = (
                            customers[customers["customerID"].astype(str) == selected_customer]
                            if "customerID" in customers.columns
                            else pd.DataFrame()
                        )

                        if not customer_info.empty:
                            info = customer_info.iloc[0]
                            c1, c2, c3 = st.columns(3)
                            c1.metric("Actual Churn", str(info.get("Churn", "N/A")))
                            prob_val = info.get("Churn_Probability_Percent", None)
                            c2.metric("Saved Churn Probability", "N/A" if pd.isna(prob_val) else f"{prob_val}%")
                            c3.metric("Risk Category", str(info.get("Churn_Risk_Category", "N/A")))

                        shap_columns = [c for c in shap_data.columns if c != "customerID"]
                        explanation = pd.DataFrame(
                            {
                                "Feature": shap_columns,
                                "SHAP Value": [
                                    pd.to_numeric(pd.Series([shap_row[c]]), errors="coerce").iloc[0]
                                    for c in shap_columns
                                ],
                            }
                        ).dropna()

                        explanation["Absolute SHAP"] = explanation["SHAP Value"].abs()
                        explanation = explanation.sort_values("Absolute SHAP", ascending=False).head(15)

                        st.markdown("### Features with the Largest SHAP Contributions")
                        fig = px.bar(
                            explanation.sort_values("SHAP Value"),
                            x="SHAP Value",
                            y="Feature",
                            orientation="h",
                            color="SHAP Value",
                            color_continuous_midpoint=0,
                            title="Individual Customer SHAP Contributions",
                        )
                        render_plotly(fig)
                        render_df(explanation[["Feature", "SHAP Value"]])

    footer("Explainable AI")


# ============================================================
# 15. RETENTION INTELLIGENCE
# ============================================================

elif page == "Retention Intelligence":
    st.title("🎯 Retention Intelligence")
    st.caption("Explore retention actions, customer priorities, and recommendations.")

    if customers is None:
        st.error("Customer retention dataset not found.")
    elif "Retention_Priority" not in customers.columns:
        st.error("Retention_Priority column is missing.")
    else:
        df = customers.copy()
        df["_prio_norm"] = normalize_title_series(df["Retention_Priority"])

        critical = df["_prio_norm"].eq("Critical").sum()
        high = df["_prio_norm"].eq("High").sum()
        normal = df["_prio_norm"].eq("Normal").sum()

        st.subheader("Retention Priority Overview")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Customers", f"{len(df):,}")
        c2.metric("Critical Priority", f"{critical:,}")
        c3.metric("High Priority", f"{high:,}")
        c4.metric("Normal Priority", f"{normal:,}")

        st.divider()
        st.subheader("Customer Retention Priorities")

        priority_data = (
            df["_prio_norm"]
            .value_counts()
            .rename_axis("Retention Priority")
            .reset_index(name="Customers")
        )
        fig = px.bar(
            priority_data,
            x="Retention Priority",
            y="Customers",
            color="Retention Priority",
            text_auto=True,
            title="Customers by Retention Priority",
        )
        render_plotly(fig)

        st.divider()
        st.subheader("Retention Recommendation Frequency")

        if retention_actions is not None:
            action_df = retention_actions.copy()
            render_df(action_df)

            text_columns = [
                c for c in action_df.columns
                if pd.api.types.is_string_dtype(action_df[c]) or action_df[c].dtype == "object"
            ]
            numeric_columns = [
                c for c in action_df.columns if pd.api.types.is_numeric_dtype(action_df[c])
            ]

            if text_columns and numeric_columns:
                action_column = text_columns[0]
                count_column = numeric_columns[0]
                chart_df = action_df[[action_column, count_column]].dropna().sort_values(
                    count_column, ascending=True
                )
                fig = px.bar(
                    chart_df,
                    x=count_column,
                    y=action_column,
                    orientation="h",
                    text_auto=True,
                    title="Frequency of Retention Actions",
                )
                fig.update_layout(
                    xaxis_title="Number of Recommendations",
                    yaxis_title="Retention Recommendation",
                    height=max(450, len(chart_df) * 45),
                )
                render_plotly(fig)
            else:
                st.info("Could not identify the recommendation and frequency columns automatically.")
        else:
            st.info("Retention recommendation frequency file was not found.")

        st.divider()
        st.subheader("Priority Customer Explorer")

        priority_filter = st.selectbox(
            "Select Retention Priority",
            ["All", "Critical", "High", "Normal"],
            key="retention_priority_filter",
        )
        priority_customers = df.copy()
        if priority_filter != "All":
            priority_customers = priority_customers[priority_customers["_prio_norm"] == priority_filter]

        retention_columns = [
            "customerID",
            "Churn",
            "Churn_Probability_Percent",
            "Churn_Risk_Category",
            "Retention_Priority",
            "Churn_Reasons",
            "Retention_Recommendations",
        ]
        available = [c for c in retention_columns if c in priority_customers.columns]
        render_df(priority_customers[available])

        export_cols = [c for c in priority_customers.columns if not c.startswith("_")]
        st.download_button(
            "⬇️ Download Retention Priority Data",
            data=priority_customers[export_cols].to_csv(index=False).encode("utf-8"),
            file_name="ChurnIQ_Retention_Priority.csv",
            mime="text/csv",
        )

    footer("Retention Intelligence")


# ============================================================
# 16. MODEL PERFORMANCE
# ============================================================

elif page == "Model Performance":
    st.title("📈 Model Performance")
    st.caption("Compare machine learning models and evaluate predictive performance.")

    if model_results is None:
        st.error("Model evaluation results file not found.")
    else:
        results = model_results.copy()
        st.subheader("Model Evaluation Results")
        render_df(results)

        numeric_columns = [c for c in results.columns if pd.api.types.is_numeric_dtype(results[c])]
        model_column = next(
            (c for c in results.columns if c.lower() in ["model", "model_name", "algorithm"]),
            None,
        )

        if model_column and numeric_columns:
            st.divider()
            st.subheader("Model Metric Comparison")

            selected_metric = st.selectbox("Select Evaluation Metric", numeric_columns, key="model_metric")
            chart_data = results[[model_column, selected_metric]].dropna().sort_values(
                selected_metric, ascending=True
            )
            fig = px.bar(
                chart_data,
                x=selected_metric,
                y=model_column,
                orientation="h",
                text_auto=".4f",
                title=f"Model Comparison - {selected_metric}",
            )
            fig.update_layout(xaxis_title=selected_metric, yaxis_title="Machine Learning Model")
            render_plotly(fig)

            st.divider()
            st.subheader("Model Selection Insights")
            st.markdown(
                """
**Deployment Model: Random Forest**

- Random Forest was selected based on its F1-score and recall performance.
- Its F1-score was approximately 0.632.
- Its recall was approximately 0.781.
- The deployed model is used for new customer predictions in ChurnIQ.

**Important:** XGBoost achieved the highest ROC-AUC in the recorded model comparison.
Random Forest was selected for deployment using the chosen F1-score and recall criteria.
"""
            )
        else:
            st.info("Model name or numeric metric columns could not be identified.")

    footer("Model Performance")


# ============================================================
# 17. ORACLE INSIGHTS
# ============================================================

elif page == "Oracle Insights":
    st.title("🗄️ Oracle Database Insights")
    st.caption("Explore customer churn and retention data integrated through Oracle SQL.")

    if oracle_data is None:
        st.error("Oracle combined customer data file not found.")
    else:
        oracle_df = oracle_data.copy()
        oracle_df.columns = [str(c).strip().upper() for c in oracle_df.columns]

        st.subheader("Oracle Data Overview")
        st.write(
            "This section presents the saved customer data exported from "
            "the Oracle database integration workflow."
        )

        total_records = len(oracle_df)
        actual_churn = (
            oracle_df["ACTUAL_CHURN"].astype(str).str.strip().str.lower().eq("yes").sum()
            if "ACTUAL_CHURN" in oracle_df.columns
            else 0
        )
        predicted_churn = (
            pd.to_numeric(oracle_df["PREDICTED_CHURN"], errors="coerce").eq(1).sum()
            if "PREDICTED_CHURN" in oracle_df.columns
            else 0
        )

        c1, c2, c3 = st.columns(3)
        c1.metric("Oracle Records", f"{total_records:,}")
        c2.metric("Actual Churn", f"{actual_churn:,}")
        c3.metric("Predicted Churn", f"{predicted_churn:,}")

        st.divider()
        st.subheader("Oracle Customer Records")
        render_df(oracle_df)

        st.download_button(
            "⬇️ Download Oracle Customer Data",
            data=oracle_df.to_csv(index=False).encode("utf-8"),
            file_name="ChurnIQ_Oracle_Customer_Data.csv",
            mime="text/csv",
        )

        st.divider()

        if "CHURN_RISK_CATEGORY" in oracle_df.columns:
            st.subheader("Oracle Churn Risk Distribution")
            risk_data = (
                normalize_title_series(oracle_df["CHURN_RISK_CATEGORY"])
                .value_counts()
                .rename_axis("Risk Category")
                .reset_index(name="Customers")
            )
            fig = px.pie(
                risk_data,
                names="Risk Category",
                values="Customers",
                hole=0.55,
                title="Oracle Customer Risk Distribution",
            )
            render_plotly(fig)

        if "RETENTION_PRIORITY" in oracle_df.columns:
            st.subheader("Oracle Retention Priority")
            priority_data = (
                normalize_title_series(oracle_df["RETENTION_PRIORITY"])
                .value_counts()
                .rename_axis("Retention Priority")
                .reset_index(name="Customers")
            )
            fig = px.bar(
                priority_data,
                x="Retention Priority",
                y="Customers",
                color="Retention Priority",
                text_auto=True,
                title="Oracle Retention Priority Distribution",
            )
            render_plotly(fig)

        st.caption(
            "These are saved Oracle integration records. They represent "
            "the historical exported analysis and are not automatically "
            "refreshed by new Streamlit predictions."
        )

    footer("Oracle Database Insights")