import streamlit as st
import re

# Page Configuration
st.set_page_config(page_title="AI Privacy Risk Awareness Tool", page_icon="🔐")

# Title
st.title("🔐 AI Privacy Risk Awareness Tool")
st.subheader("Analyze and Detect Privacy Risks Using Artificial Intelligence")

st.write(
    "This tool helps users identify potential privacy risks in their digital activities."
)

# User Input
user_input = st.text_area(
    "Enter text to analyze for privacy risks:",
    placeholder="Example: My email is john@gmail.com and my bank account number is 1234567890"
)

# Privacy Risk Analysis Function
def analyze_privacy(text):
    risks = []

    # Email Detection
    if re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", text):
        risks.append("📧 Email address detected – Risk of phishing or spam.")

    # Phone Number Detection
    if re.search(r"\b\d{10}\b", text):
        risks.append("📱 Phone number detected – Risk of misuse.")

    # Credit Card Detection
    if re.search(r"\b\d{16}\b", text):
        risks.append("💳 Credit card number detected – High privacy risk.")

    # Sensitive Keywords
    keywords = ["aadhaar", "pan", "bank", "account", "password", "otp"]
    for word in keywords:
        if word.lower() in text.lower():
            risks.append(f"⚠️ Sensitive information detected: {word.upper()}.")

    if not risks:
        risks.append("✅ No major privacy risks detected.")

    return risks

# Analyze Button
if st.button("Analyze Privacy Risk"):
    if user_input.strip():
        results = analyze_privacy(user_input)

        st.subheader("🔍 Privacy Risk Analysis Result")
        for risk in results:
            st.write(risk)

        st.subheader("🛡️ Recommendations")
        st.write("• Avoid sharing sensitive personal information online.")
        st.write("• Use strong and unique passwords.")
        st.write("• Enable Two-Factor Authentication (2FA).")
        st.write("• Verify website authenticity before entering data.")
        st.write("• Keep your software updated.")
    else:
        st.warning("Please enter some text for analysis.")

# Sidebar
st.sidebar.title("📊 Project Details")
st.sidebar.write("**Project Title:** AI Privacy Risk Awareness Tool")
st.sidebar.write("**Course:** Basic AI Tools & Applications")
st.sidebar.write("**University:** Brainware University")

st.sidebar.title("⚙️ Technologies Used")
st.sidebar.write("- Artificial Intelligence")
st.sidebar.write("- Natural Language Processing")
st.sidebar.write("- Python")
st.sidebar.write("- Streamlit")