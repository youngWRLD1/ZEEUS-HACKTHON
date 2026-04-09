import streamlit as st
import pandas as pd

st.set_page_config(page_title="ZEEUS Evaluator", layout="wide")

# ZEEUS Brand Colors
GREEN_LIGHT = "#B9E021"
GREEN_MED = "#8CC63F"
GREEN_MAIN = "#39B54A"
GREEN_DARK = "#00654A"

# Initialize session state
if 'evaluations' not in st.session_state:
    st.session_state.evaluations = []

st.title("🌱 ZEEUS Sustainability Evaluator")
st.markdown("##### Zero Emissions Entrepreneurship for Universal Sustainability")

# ==========================================
# MODULE 1: INITIAL INPUTS (Sidebar)
# ==========================================
st.sidebar.header("1. Startup Details")

startup_name = st.sidebar.text_input("Startup Name", "My Startup")
country = st.sidebar.selectbox("Country", ["South Africa", "Germany", "USA", "Brazil", "India", "Other"])
nace_division = st.sidebar.selectbox("NACE Division", [f"{i:02d}" for i in range(1, 100)])
offering_type = st.sidebar.radio("Offering Type", ["Product", "Service"])
launched = st.sidebar.radio("Launched?", ["Yes", "No"])

stage_options = [
    "Ideation", "Validation", "Prototype/MVP", "Pre-Launch", 
    "Launch", "Post Launch", "Product-Market Fit", "Growth & Channel Fit",
    "Revenue Validation", "Operational Foundation", "Early Scale"
]
current_stage = st.sidebar.selectbox("Current Stage", stage_options)

# ==========================================
# MODULE 2: STAGE I - ECONOMIC INDICATORS
# ==========================================
st.sidebar.header("2. Economic Assessment (0-3)")
st.sidebar.markdown("*0=Not evaluated, 1=Below avg, 2=Avg, 3=Above avg*")

def economic_score(label):
    return st.sidebar.selectbox(label, [0, 1, 2, 3], 
                               format_func=lambda x: {0: "Not evaluated", 1: "Below average", 2: "Average", 3: "Above average"}[x])

econ_roi = economic_score("ROI")
econ_irr = economic_score("IRR")
econ_npv = economic_score("NPV")
econ_payback = economic_score("Payback Period")
econ_sensitivity = economic_score("Sensitivity Analysis")
econ_usp = economic_score("USP/Strategic Fit")
econ_market = economic_score("Market Growth")

economic_total = sum([econ_roi, econ_irr, econ_npv, econ_payback, econ_sensitivity, econ_usp, econ_market])

# ==========================================
# MODULE 3: STAGE I - ENVIRONMENTAL (E1-E5)
# ==========================================
st.sidebar.header("3. Environmental Impact")

def environmental_indicator(code, name):
    st.sidebar.markdown(f"**{code}: {name}**")
    is_na = st.sidebar.checkbox(f"{code} Not Applicable", key=f"{code}_na")
    
    if is_na:
        return 0
    
    magnitude = st.sidebar.selectbox(f"{code} Magnitude", [1, 2, 3, 4], 
                                    format_func=lambda x: {1: "Low", 2: "Moderate", 3: "Significant", 4: "High"}[x],
                                    key=f"{code}_mag")
    scale = st.sidebar.selectbox(f"{code} Scale", [1, 2, 3, 4], 
                                format_func=lambda x: {1: "Low", 2: "Moderate", 3: "Significant", 4: "High"}[x],
                                key=f"{code}_scale")
    irrev = st.sidebar.selectbox(f"{code} Irreversibility", [1, 2, 3, 4], 
                                format_func=lambda x: {1: "Low", 2: "Moderate", 3: "Significant", 4: "High"}[x],
                                key=f"{code}_irrev")
    likelihood = st.sidebar.selectbox(f"{code} Likelihood", [0.25, 0.5, 0.75, 1.0], 
                                     format_func=lambda x: {0.25: "Rare", 0.5: "Could occur", 0.75: "Likely", 1.0: "Very likely"}[x],
                                     key=f"{code}_like")
    
    # Formula: (M + S + I) * L / 3
    score = ((magnitude + scale + irrev) * likelihood) / 3
    return score

e1_climate = environmental_indicator("E1", "Climate Change")
e2_pollution = environmental_indicator("E2", "Pollution")
e3_water = environmental_indicator("E3", "Water & Marine")
e4_biodiversity = environmental_indicator("E4", "Biodiversity")
e5_circular = environmental_indicator("E5", "Circular Economy")

# ==========================================
# MODULE 4: STAGE I - SOCIAL & GOVERNANCE
# ==========================================
st.sidebar.header("4. Social & Governance")

s1_workforce = environmental_indicator("S1", "Own Workforce")
s2_supply = environmental_indicator("S2", "Supply Chain")
s3_communities = environmental_indicator("S3", "Communities")
s4_consumers = environmental_indicator("S4", "Consumers")
g1_ethics = environmental_indicator("G1", "Corporate Ethics")

# ==========================================
# MODULE 5: STAGE II - RISKS (3×3 Matrix)
# ==========================================
st.sidebar.header("5. Risk Assessment (Stage II)")

# Lookup dictionaries matching Excel
impact_lookup = {"High": 4, "Significant": 3, "Moderate": 2, "Low": 1, "N/A": 0}
prob_lookup = {"Very likely": 1.0, "Likely": 0.75, "Could occur": 0.5, "Rare": 0.25, "N/A": 0}

def risk_item(name):
    st.sidebar.markdown(f"**{name}**")
    is_na = st.sidebar.checkbox(f"{name} Not Applicable", key=f"risk_{name}_na")
    
    if is_na:
        return 0, "Neutral"
    
    impact = st.sidebar.selectbox(f"{name} Impact", ["High", "Significant", "Moderate", "Low"], key=f"risk_imp_{name}")
    probability = st.sidebar.selectbox(f"{name} Probability", ["Very likely", "Likely", "Could occur", "Rare"], key=f"risk_prob_{name}")
    
    score = impact_lookup[impact] * prob_lookup[probability]
    
    # Rating logic
    if score >= 3.0:
        rating = "Critical"
    elif score >= 2.0:
        rating = "Severe"
    elif score >= 1.0:
        rating = "Moderate"
    elif score > 0:
        rating = "Sustainable"
    else:
        rating = "Neutral"
    
    return score, rating

risk1, rating1 = risk_item("Climate Policy Risk")
risk2, rating2 = risk_item("Water Scarcity")
risk3, rating3 = risk_item("Supply Chain Disruption")

all_risks = [r for r in [risk1, risk2, risk3] if r > 0]
risk_overall = sum(all_risks) / len(all_risks) if all_risks else 0

# ==========================================
# MODULE 6: STAGE II - OPPORTUNITIES
# ==========================================
st.sidebar.header("6. Opportunity Assessment")

def opp_item(name):
    st.sidebar.markdown(f"**{name}**")
    is_na = st.sidebar.checkbox(f"{name} Not Applicable", key=f"opp_{name}_na")
    
    if is_na:
        return 0, "Neutral"
    
    likelihood = st.sidebar.selectbox(f"{name} Likelihood", ["Very likely", "Likely", "Could occur", "Rare"], key=f"opp_like_{name}")
    impact = st.sidebar.selectbox(f"{name} Impact", ["High", "Significant", "Moderate", "Low"], key=f"opp_imp_{name}")
    
    score = prob_lookup[likelihood] * impact_lookup[impact]
    
    if score >= 3.0:
        rating = "Great"
    elif score >= 2.0:
        rating = "Sustainable"
    elif score >= 1.0:
        rating = "Reasonable"
    elif score > 0:
        rating = "Small"
    else:
        rating = "Neutral"
    
    return score, rating

opp1, opp_rating1 = opp_item("Market Expansion")
opp2, opp_rating2 = opp_item("Resource Efficiency")
opp3, opp_rating3 = opp_item("Green Premium Pricing")

all_opps = [o for o in [opp1, opp2, opp3] if o > 0]
opp_overall = sum(all_opps) / len(all_opps) if all_opps else 0

# ==========================================
# DASHBOARD DISPLAY
# ==========================================
st.header("📊 Evaluation Dashboard")

# Material Topics Detection (Threshold = 2.0)
material_topics = []
env_scores = {
    "E1 Climate Change": e1_climate,
    "E2 Pollution": e2_pollution,
    "E3 Water": e3_water,
    "E4 Biodiversity": e4_biodiversity,
    "E5 Circular Economy": e5_circular,
    "S1 Workforce": s1_workforce,
    "S2 Supply Chain": s2_supply,
    "S3 Communities": s3_communities,
    "S4 Consumers": s4_consumers,
    "G1 Ethics": g1_ethics
}

for topic, score in env_scores.items():
    if score >= 2.0:
        material_topics.append(topic)

# Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Economic Total", economic_total)
col2.metric("Avg Environmental", f"{sum([e1_climate, e2_pollution, e3_water, e4_biodiversity, e5_circular])/5:.2f}")
col3.metric("Risk Overall", f"{risk_overall:.2f}", rating1 if risk_overall > 0 else "Neutral")
col4.metric("Opportunity Overall", f"{opp_overall:.2f}", opp_rating1 if opp_overall > 0 else "Neutral")

# Material Topics Alert
st.subheader("⚠️ Material Topics (Score ≥ 2.0)")
if material_topics:
    st.error(f"**{len(material_topics)} material topics identified:** {', '.join(material_topics)}")
else:
    st.success("✅ No material topics above threshold")

# Charts
st.subheader("Topic Scores")
chart_data = {
    "E1 Climate": e1_climate,
    "E2 Pollution": e2_pollution,
    "E3 Water": e3_water,
    "E4 Biodiversity": e4_biodiversity,
    "E5 Circular": e5_circular,
    "S1 Workforce": s1_workforce,
    "S2 Supply": s2_supply,
    "S3 Communities": s3_communities,
    "S4 Consumers": s4_consumers,
    "G1 Ethics": g1_ethics,
    "Threshold": [2.0] * 10
}
st.bar_chart(chart_data)

# ==========================================
# SAVE & EXPORT
# ==========================================
if st.sidebar.button("💾 Save Evaluation"):
    evaluation = {
        "Startup": startup_name,
        "Stage": current_stage,
        "Economic": economic_total,
        "E1_Climate": round(e1_climate, 2),
        "E2_Pollution": round(e2_pollution, 2),
        "Risk_Overall": round(risk_overall, 2),
        "Opportunity_Overall": round(opp_overall, 2),
        "Material_Topics_Count": len(material_topics)
    }
    st.session_state.evaluations.append(evaluation)
    st.sidebar.success(f"Saved {startup_name}!")

# ==========================================
# PDF EXPORT FUNCTION
# ==========================================
from fpdf import FPDF

def generate_pdf(eval_data):
    pdf = FPDF()
    pdf.add_page()
    
    # Header
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'ZEEUS Sustainability Evaluation Report', 0, 1, 'C')
    pdf.ln(5)
    
    # Startup Info
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, f"Startup: {eval_data.get('Startup', 'N/A')}", 0, 1)
    pdf.cell(0, 10, f"Stage: {eval_data.get('Stage', 'N/A')}", 0, 1)
    pdf.ln(5)
    
    # Scores Section
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Assessment Scores', 0, 1)
    pdf.set_font('Arial', '', 11)
    
    pdf.cell(0, 8, f"Economic Total: {eval_data.get('Economic', 0)}", 0, 1)
    pdf.cell(0, 8, f"E1 Climate Score: {eval_data.get('E1_Climate', 0)}", 0, 1)
    pdf.cell(0, 8, f"E2 Pollution Score: {eval_data.get('E2_Pollution', 0)}", 0, 1)
    pdf.cell(0, 8, f"Risk Overall: {eval_data.get('Risk_Overall', 0)}", 0, 1)
    pdf.cell(0, 8, f"Opportunity Overall: {eval_data.get('Opportunity_Overall', 0)}", 0, 1)
    pdf.cell(0, 8, f"Material Topics Count: {eval_data.get('Material_Topics_Count', 0)}", 0, 1)
    
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 10, 'Generated by ZEEUS Sustainability Evaluator', 0, 1, 'C')
    
    return bytes(pdf.output(dest='S'))

# Add PDF button after CSV
if st.session_state.evaluations:
    latest = st.session_state.evaluations[-1]
    try:
        pdf_bytes = generate_pdf(latest)
        st.download_button(
            "📄 Download PDF Report",
            pdf_bytes,
            f"{latest['Startup']}_ZEEUS_Report.pdf",
            "application/pdf"
        )
    except Exception as e:
        st.error(f"PDF generation error: {e}")