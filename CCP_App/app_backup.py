
import streamlit as st
import textwrap

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ChurnIQ | Customer Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# HTML RENDERING HELPER
# ==========================================

def render_html(content):
    st.markdown(
        textwrap.dedent(content),
        unsafe_allow_html=True
    )


# ==========================================
# CUSTOM CSS
# ==========================================

render_html("""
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
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    [data-testid="stHeader"] {
        background: #0B1120;
    }

    .hero {
        background: linear-gradient(120deg, #14243C, #123B47);
        border: 1px solid #285566;
        border-radius: 22px;
        padding: 48px 42px;
        margin-bottom: 32px;
    }

    .eyebrow {
        color: #55D7C8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .hero h1 {
        color: #FFFFFF;
        font-size: 43px;
        font-weight: 800;
        line-height: 1.25;
        margin: 18px 0;
    }

    .hero p {
        color: #C0D0DF;
        font-size: 15px;
        line-height: 1.9;
        max-width: 750px;
    }

    .hero-tag {
        display: inline-block;
        background: #1B4650;
        border: 1px solid #367B7D;
        color: #76E5D6;
        padding: 9px 15px;
        border-radius: 30px;
        font-size: 11px;
        margin-top: 16px;
        font-weight: 600;
    }

    .section-title {
        color: #F1F5FB;
        font-size: 23px;
        font-weight: 700;
        margin-top: 30px;
        margin-bottom: 8px;
    }

    .section-subtitle {
        color: #91A3B9;
        font-size: 14px;
        margin-bottom: 22px;
    }

    .feature-card {
        background: #121E32;
        border: 1px solid #263851;
        border-radius: 16px;
        padding: 24px;
        min-height: 190px;
        margin-bottom: 16px;
        transition: border 0.3s ease;
    }

    .feature-card:hover {
        border: 1px solid #55D7C8;
    }

    .feature-number {
        color: #55D7C8;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.5px;
    }

    .feature-card h3 {
        color: #F4F7FC;
        font-size: 17px;
        margin-top: 17px;
        margin-bottom: 10px;
    }

    .feature-card p {
        color: #9EADC1;
        font-size: 13px;
        line-height: 1.8;
    }

    .workflow {
        background: #121E32;
        border: 1px solid #263851;
        border-radius: 16px;
        padding: 24px;
        margin-top: 15px;
    }

    .workflow-item {
        color: #DCE6F5;
        padding: 15px 5px;
        border-bottom: 1px solid #263851;
        font-size: 14px;
    }

    .workflow-item:last-child {
        border-bottom: none;
    }

    .step-number {
        color: #55D7C8;
        font-weight: 700;
        margin-right: 12px;
    }

    .info-card {
        background: #121E32;
        border: 1px solid #263851;
        border-radius: 16px;
        padding: 26px;
        margin-top: 15px;
    }

    .info-card h3 {
        color: #55D7C8;
        font-size: 17px;
        margin-bottom: 12px;
    }

    .info-card p {
        color: #B1C0D2;
        font-size: 14px;
        line-height: 1.8;
    }

    .footer {
        color: #71839B;
        text-align: center;
        font-size: 12px;
        margin-top: 50px;
        padding-top: 22px;
        border-top: 1px solid #263851;
        line-height: 2;
    }

    div[data-testid="stRadio"] label {
        color: #DCE6F5;
    }

    </style>
""")


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    render_html("""
        <div style="padding:15px 5px 25px 5px;">

            <div style="
                font-size:11px;
                color:#55D7C8;
                letter-spacing:2px;
                font-weight:700;">
                CUSTOMER INTELLIGENCE
            </div>

            <div style="
                font-size:27px;
                font-weight:800;
                color:white;
                margin-top:9px;">
                ChurnIQ
            </div>

            <div style="
                font-size:12px;
                color:#91A3B9;
                margin-top:4px;">
                AI Retention Platform
            </div>

        </div>
    """)

    st.divider()

    st.caption("NAVIGATION")

    page = st.radio(
        "Navigate",
        ["Home", "Project Overview"],
        label_visibility="collapsed"
    )

    st.divider()

    render_html("""
        <div style="
            font-size:11px;
            color:#8193AA;
            line-height:2;">

            <b style="color:#55D7C8;">PROJECT</b><br>
            Smart Customer Churn Predictor<br><br>

            <b style="color:#55D7C8;">TECHNOLOGY</b><br>
            Python · Machine Learning<br>
            Oracle SQL · Power BI · Streamlit

        </div>
    """)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    render_html("""
        <div class="hero">

            <div class="eyebrow">
                INTELLIGENT CUSTOMER RETENTION
            </div>

            <h1>
                Predict Churn.<br>
                Understand Customers.<br>
                <span style="color:#55D7C8;">
                    Retain with Intelligence.
                </span>
            </h1>

            <p>
                An AI-powered customer intelligence platform
                designed to identify potential churn, understand
                customer behaviour, and support smarter
                retention decisions.
            </p>

            <div class="hero-tag">
                MACHINE LEARNING &nbsp; | &nbsp;
                EXPLAINABLE AI &nbsp; | &nbsp;
                RETENTION ANALYTICS
            </div>

        </div>
    """)

    render_html("""
        <div class="section-title">
            Platform Capabilities
        </div>

        <div class="section-subtitle">
            An integrated workflow for data-driven customer retention.
        </div>
    """)

    features = [
        (
            "01",
            "Churn Prediction",
            "Identify customers who may discontinue their subscription "
            "using a trained machine learning model."
        ),
        (
            "02",
            "Explainable AI",
            "Understand the important factors influencing individual "
            "customer churn predictions."
        ),
        (
            "03",
            "Retention Intelligence",
            "Generate actionable retention recommendations based "
            "on customer characteristics and risk."
        ),
        (
            "04",
            "Customer Analytics",
            "Explore customer behaviour, churn patterns, and "
            "retention priorities."
        ),
        (
            "05",
            "Business Impact",
            "Evaluate potential retention outcomes through "
            "business impact simulation."
        ),
        (
            "06",
            "Data Integration",
            "Connect analytical workflows using Python, Oracle SQL, "
            "and Power BI."
        )
    ]

    for start in range(0, len(features), 3):

        columns = st.columns(3)

        for column, feature in zip(
            columns,
            features[start:start + 3]
        ):

            with column:

                render_html(f"""
                    <div class="feature-card">

                        <div class="feature-number">
                            MODULE / {feature[0]}
                        </div>

                        <h3>{feature[1]}</h3>

                        <p>{feature[2]}</p>

                    </div>
                """)

    render_html("""
        <div class="section-title">
            How the Platform Works
        </div>

        <div class="section-subtitle">
            From customer data to intelligent retention decisions.
        </div>

        <div class="workflow">

            <div class="workflow-item">
                <span class="step-number">01</span>
                Customer Data Processing
            </div>

            <div class="workflow-item">
                <span class="step-number">02</span>
                Machine Learning Prediction
            </div>

            <div class="workflow-item">
                <span class="step-number">03</span>
                Churn Risk & Explanation
            </div>

            <div class="workflow-item">
                <span class="step-number">04</span>
                Personalized Retention Recommendations
            </div>

            <div class="workflow-item">
                <span class="step-number">05</span>
                Business Impact & Analytics
            </div>

        </div>

        <div class="footer">
            ChurnIQ | Smart Customer Churn Predictor
            & AI Retention Copilot
            <br>
            Data-driven decisions. Smarter customer retention.
        </div>
    """)


# ==========================================
# PROJECT OVERVIEW PAGE
# ==========================================

elif page == "Project Overview":

    render_html("""
        <div class="hero">

            <div class="eyebrow">
                PROJECT PURPOSE
            </div>

            <h1>
                From Customer Data to
                <span style="color:#55D7C8;">
                    Retention Decisions.
                </span>
            </h1>

            <p>
                This project brings together customer analytics,
                machine learning, explainable predictions, and
                retention strategies in one integrated platform.
            </p>

        </div>
    """)

    render_html("""
        <div class="section-title">
            Project Architecture
        </div>

        <div class="section-subtitle">
            Technologies and analytical components used in this project.
        </div>
    """)

    col1, col2 = st.columns(2)

    with col1:

        render_html("""
            <div class="info-card">
                <h3>Machine Learning</h3>
                <p>
                    Customer churn prediction, model evaluation,
                    risk classification, and explainable predictions.
                </p>
            </div>
        """)

    with col2:

        render_html("""
            <div class="info-card">
                <h3>Database Development</h3>
                <p>
                    Oracle SQL for customer data management,
                    integration, and analytical queries.
                </p>
            </div>
        """)

    col3, col4 = st.columns(2)

    with col3:

        render_html("""
            <div class="info-card">
                <h3>Business Intelligence</h3>
                <p>
                    Power BI dashboards for customer churn,
                    retention priorities, and business insights.
                </p>
            </div>
        """)

    with col4:

        render_html("""
            <div class="info-card">
                <h3>Application Development</h3>
                <p>
                    Streamlit interface for interactive customer
                    intelligence and retention workflows.
                </p>
            </div>
        """)

    render_html("""
        <div class="section-title">
            Business Objective
        </div>

        <div class="info-card">
            <p>
                Help subscription businesses identify potential
                churners, understand the reasons behind churn risk,
                and prioritize appropriate customer retention actions.
            </p>
        </div>

        <div class="section-title">
            Technology Stack
        </div>
    """)

    st.write(
        "Python  |  Pandas  |  Scikit-learn  |  "
        "Oracle Database  |  Power BI  |  Streamlit"
    )

    render_html("""
        <div class="footer">
            ChurnIQ | Smart Customer Churn Predictor
            & AI Retention Copilot
        </div>
    """)
