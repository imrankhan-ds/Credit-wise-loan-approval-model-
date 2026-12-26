import streamlit as st
import pandas as pd
import joblib

# PAGE CONFIGURATION
st.set_page_config(
    page_title="CreditWise | Loan Intelligence",
    page_icon="🏦",
    layout="wide"
)

# LOAD MODEL
saved_data = joblib.load("creditwise_model.pkl")

model = saved_data["model"]
scaler = saved_data["scaler"]
feature_columns = saved_data["feature_columns"]

GENDER_MAPPING = {"Female": 0, "Male": 1}
EDUCATION_MAPPING = {"Graduate": 0, "Undergraduate": 1}

# PROFESSIONAL CSS
st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

[data-testid="stSidebar"] {
    background-color: #10243A;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #10243A, #075B70);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 750;
}

.hero p {
    color: #D6E8F0 !important;
    font-size: 15px;
}

.section-heading {
    color: #10243A;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

label {
    color: #243B53 !important;
    font-weight: 600 !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: white !important;
    border: 1px solid #D7E0EA !important;
    border-radius: 9px !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="input"] input {
    color: #172B4D !important;
}

.stButton > button {
    background: #087E8B !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px;
    font-size: 16px !important;
    font-weight: 650 !important;
}

.stButton > button:hover {
    background: #05636D !important;
    color: white !important;
}

.result-card {
    background: white;
    border: 1px solid #DCE5EE;
    border-radius: 14px;
    padding: 22px;
    min-height: 125px;
}

.result-label {
    color: #52677E;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 12px;
}

.result-value {
    color: #10243A;
    font-size: 31px;
    font-weight: 750;
}

.approved {
    background: #E6F5ED;
    border: 1px solid #A7DCC0;
    color: #12633D;
    padding: 20px;
    border-radius: 12px;
    font-size: 19px;
    font-weight: 700;
}

.rejected {
    background: #FCEBEC;
    border: 1px solid #F1B8BC;
    color: #A32632;
    padding: 20px;
    border-radius: 12px;
    font-size: 19px;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #718096;
    font-size: 13px;
    padding: 20px;
    border-top: 1px solid #DCE5EE;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:

    st.markdown("## 🏦 CreditWise")
    st.markdown("---")

    st.markdown("### Loan Intelligence")

    st.write(
        "A machine-learning based application "
        "for analysing loan approval applications."
    )

    st.markdown("---")

    st.markdown("### Project Information")

    st.write("Model: Logistic Regression")
    st.write("Framework: Streamlit")
    st.write("Task: Loan Approval Prediction")

    st.markdown("---")

    st.caption("CreditWise Loan System")

# HEADER
st.markdown("""
<div class="hero">
    <h1>CreditWise Loan System</h1>
    <p>Intelligent Loan Approval Prediction Platform</p>
    <p>Evaluate applicant information and generate machine-learning predictions.</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Complete the applicant information below "
    "to analyse the loan application."
)

# PERSONAL INFORMATION
st.markdown(
    '<div class="section-heading">👤 Personal Information</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", 18, 100, 30)
    gender = st.selectbox("Gender", ["Female", "Male"])

with col2:
    marital_status = st.selectbox(
        "Marital Status", ["Single", "Married"]
    )
    dependents = st.number_input(
        "Number of Dependents", 0, 10, 1
    )

with col3:
    education = st.selectbox(
        "Education Level", ["Graduate", "Undergraduate"]
    )
    employment_status = st.selectbox(
        "Employment Status",
        ["Salaried", "Self-employed", "Unemployed"]
    )

st.markdown("---")

# FINANCIAL INFORMATION
st.markdown(
    '<div class="section-heading">💰 Financial Information</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    applicant_income = st.number_input(
        "Applicant Monthly Income (₹)",
        min_value=0,
        value=50000
    )
    coapplicant_income = st.number_input(
        "Co-applicant Monthly Income (₹)",
        min_value=0,
        value=20000
    )

with col2:
    savings = st.number_input(
        "Savings (₹)", min_value=0, value=100000
    )
    collateral_value = st.number_input(
        "Collateral Value (₹)", min_value=0, value=500000
    )

with col3:
    credit_score = st.number_input(
        "Credit Score", 300, 900, 750
    )
    dti_ratio = st.number_input(
        "Debt-to-Income Ratio",
        min_value=0.0,
        max_value=1.0,
        value=0.25,
        step=0.01,
        format="%.4f"
    )

st.markdown("---")

# LOAN APPLICATION DETAILS
st.markdown(
    '<div class="section-heading">🏠 Loan Application Details</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    loan_amount = st.number_input(
        "Requested Loan Amount (₹)",
        min_value=0,
        value=500000
    )
    loan_term = st.number_input(
        "Loan Term (Months)", min_value=1, value=60
    )

with col2:
    loan_purpose = st.selectbox(
        "Loan Purpose",
        ["Home", "Education", "Personal", "Car"]
    )
    property_area = st.selectbox(
        "Property Area",
        ["Urban", "Semiurban", "Rural"]
    )

with col3:
    existing_loans = st.number_input(
        "Existing Loans", min_value=0, value=0
    )
    employer_category = st.selectbox(
        "Employer Category",
        ["Government", "MNC", "Private", "Other"]
    )

# PREDICTION
st.markdown("---")
st.markdown("### Ready to analyse the application?")

if st.button("Analyse Loan Application", use_container_width=True):

    input_values = {
        "Applicant_Income": applicant_income,
        "Coapplicant_Income": coapplicant_income,
        "Age": age,
        "Dependents": dependents,
        "Credit_Score": credit_score,
        "Existing_Loans": existing_loans,
        "DTI_Ratio": dti_ratio,
        "Savings": savings,
        "Collateral_Value": collateral_value,
        "Loan_Amount": loan_amount,
        "Loan_Term": loan_term,
        "Education_Level": EDUCATION_MAPPING[education],
        "Gender": GENDER_MAPPING[gender],

        "Employment_Status_Salaried":
            int(employment_status == "Salaried"),

        "Employment_Status_Self-employed":
            int(employment_status == "Self-employed"),

        "Employment_Status_Unemployed":
            int(employment_status == "Unemployed"),

        "Marital_Status_Single":
            int(marital_status == "Single"),

        "Loan_Purpose_Car":
            int(loan_purpose == "Car"),

        "Loan_Purpose_Education":
            int(loan_purpose == "Education"),

        "Loan_Purpose_Home":
            int(loan_purpose == "Home"),

        "Loan_Purpose_Personal":
            int(loan_purpose == "Personal"),

        "Property_Area_Semiurban":
            int(property_area == "Semiurban"),

        "Property_Area_Urban":
            int(property_area == "Urban"),

        "Employer_Category_Government":
            int(employer_category == "Government"),

        "Employer_Category_MNC":
            int(employer_category == "MNC"),

        "Employer_Category_Private":
            int(employer_category == "Private"),

        "Employer_Category_Unemployed":
            int(employer_category == "Unemployed")
    }

    input_data = pd.DataFrame([input_values])

    input_data = input_data[feature_columns]

    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)

    probability = model.predict_proba(scaled_data)

    approval_probability = probability[0][1] * 100
    rejection_probability = probability[0][0] * 100

    # RESULTS
    st.markdown("---")

    st.markdown(
        '<div class="section-heading">📊 Application Analysis Result</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Approval Probability</div>
            <div class="result-value">{approval_probability:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Rejection Probability</div>
            <div class="result-value">{rejection_probability:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if prediction[0] == 1:
        st.markdown("""
        <div class="approved">
            ✓ Loan Application Approved
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="rejected">
            ✕ Loan Application Rejected
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.progress(
        int(round(approval_probability)),
        text=f"Approval probability: {approval_probability:.2f}%"
    )

    st.caption(
        "This result is generated by a machine-learning model "
        "and is not an actual bank lending decision."
    )

# FOOTER
st.markdown("""
<div class="footer">
    <b>CreditWise Loan System</b><br>
    Machine Learning Project | Logistic Regression<br>
    © 2026 CreditWise
</div>
""", unsafe_allow_html=True)