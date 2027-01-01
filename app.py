
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LifeGuard AI",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #12345a;
}
.subtitle {
    color: #64748b;
    font-size: 16px;
}
div.stButton > button {
    background-color: #1769aa;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
    width: 100%;
    min-height: 42px;
}
div.stButton > button:hover {
    background-color: #0d4778;
    color: white;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. API CONFIGURATION
# ==========================================

def get_api_key():
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY", "")


def get_client():
    api_key = get_api_key()

    if not api_key:
        return None

    return Groq(api_key=api_key)


MODEL_NAME = "openai/gpt-oss-120b"


def ask_ai(prompt, system_prompt=None):
    client = get_client()

    if client is None:
        return "ERROR: Groq API key is missing. Please configure GROQ_API_KEY."

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt or (
                        "You are LifeGuard AI, an emergency preparedness "
                        "and disaster safety assistant. Give clear, "
                        "practical, responsible guidance. Never invent "
                        "emergency contacts, live conditions, or verified "
                        "evacuation routes. For immediate danger, tell users "
                        "to contact local emergency services. Never replace "
                        "professional medical or rescue assistance."
                    )
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.4,
            max_completion_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Error: {str(e)}"


# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🚨 LifeGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart Emergency & Disaster Management Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("🚨 LifeGuard AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "AI Emergency Assistant",
        "Disaster Risk Analysis",
        "First Aid Guidance",
        "Emergency Checklist",
        "Emergency Report"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "LifeGuard AI provides educational safety guidance. "
    "It does not replace emergency responders, doctors, "
    "or official disaster authorities."
)

# ==========================================
# 6. SESSION STATE
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "reports" not in st.session_state:
    st.session_state.reports = []

# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.subheader("Welcome to LifeGuard AI 👋")

    st.write(
        "An intelligent platform designed to help people "
        "understand emergency situations and prepare safer responses."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Modules", "5")
    col2.metric("Languages", "2")
    col3.metric("Platform", "AI Powered")

    st.subheader("Our Main Features")

    c1, c2 = st.columns(2)

    with c1:
        st.info("🤖 **AI Emergency Assistant**\n\n"
                "Get AI-based emergency preparedness guidance.")

        st.info("🌊 **Disaster Risk Analysis**\n\n"
                "Analyze risks based on information you provide.")

        st.info("🩹 **First Aid Guidance**\n\n"
                "Learn basic first-aid steps.")

    with c2:
        st.info("🎒 **Emergency Checklist**\n\n"
                "Prepare essential emergency supplies.")

        st.info("📄 **Emergency Reports**\n\n"
                "Generate and download safety reports.")

    st.success(
        "LifeGuard AI is ready to help you prepare for emergencies."
    )

# ==========================================
# 8. AI EMERGENCY ASSISTANT
# ==========================================

elif page == "AI Emergency Assistant":

    st.subheader("🤖 AI Emergency Assistant")

    st.write("Ask questions about emergency preparedness and safety.")

    language = st.selectbox(
        "Select Language",
        ["English", "Urdu"]
    )

    user_question = st.text_area(
        "Describe your emergency or ask a question:",
        placeholder="Example: What should I do during an earthquake?"
    )

    if st.button("Get AI Guidance"):

        if not user_question.strip():
            st.warning("Please enter your question.")

        else:
            prompt = f"""
            Answer in {language}.
            User question: {user_question}

            Provide:
            1. Immediate safety priorities.
            2. Practical recommended actions.
            3. Actions to avoid.
            4. When to contact emergency services.

            Do not claim to know live conditions or exact safe routes.
            """

            with st.spinner("LifeGuard AI is analyzing..."):
                answer = ask_ai(prompt)

            st.markdown("### AI Response")
            st.write(answer)

            st.session_state.chat_history.append({
                "question": user_question,
                "answer": answer
            })

    if st.session_state.chat_history:
        with st.expander("Previous Questions"):
            for item in reversed(st.session_state.chat_history):
                st.markdown("**Question:** " + item["question"])
                st.write(item["answer"])
                st.divider()

# ==========================================
# 9. DISASTER RISK ANALYSIS
# ==========================================

elif page == "Disaster Risk Analysis":

    st.subheader("🌍 Disaster Risk Analysis")

    disaster = st.selectbox(
        "Select Disaster Type",
        [
            "Flood",
            "Earthquake",
            "Fire",
            "Landslide",
            "Storm",
            "Road Accident",
            "Other"
        ]
    )

    location = st.text_input(
        "Enter your area or location",
        placeholder="Example: Peshawar, Pakistan"
    )

    description = st.text_area(
        "Describe the situation",
        placeholder="Describe visible danger, damage, warnings, etc."
    )

    if st.button("Analyze Disaster Risk"):

        if not description.strip():
            st.warning("Please describe the situation.")

        else:
            prompt = f"""
            Analyze this reported disaster situation.

            Disaster: {disaster}
            Location: {location}
            Situation: {description}

            Provide:
            1. Possible hazards.
            2. Qualitative risk level: Low, Moderate, High or Critical.
            3. Immediate safety precautions.
            4. Recommended next steps.
            5. When to contact emergency authorities.

            Important:
            This is a preliminary assessment based only on user input.
            Do not claim this is a verified or live risk assessment.
            Do not invent weather, flood, or earthquake data.
            """

            with st.spinner("Analyzing reported situation..."):
                result = ask_ai(prompt)

            st.markdown("### Risk Assessment")
            st.write(result)

            st.session_state.reports.append(
                f"DISASTER: {disaster}\n"
                f"LOCATION: {location}\n"
                f"DESCRIPTION: {description}\n\n"
                f"AI ASSESSMENT:\n{result}"
            )

# ==========================================
# 10. FIRST AID GUIDANCE
# ==========================================

elif page == "First Aid Guidance":

    st.subheader("🩹 First Aid Guidance")

    emergency_type = st.selectbox(
        "Select Situation",
        [
            "Minor Cuts",
            "Burns",
            "Bleeding",
            "Fractures",
            "Unconscious Person",
            "Choking",
            "Other"
        ]
    )

    details = st.text_area(
        "Describe the situation",
        placeholder="Provide basic details about the incident."
    )

    st.warning(
        "For severe injuries, unconsciousness, breathing difficulties, "
        "or major bleeding, contact emergency medical services immediately."
    )

    if st.button("Get First Aid Instructions"):

        prompt = f"""
        Provide basic first-aid educational guidance for:
        Situation: {emergency_type}
        Details: {details}

        Answer clearly with:
        1. Immediate safe actions.
        2. What not to do.
        3. Warning signs requiring urgent medical help.
        4. When professional medical care is needed.

        Never diagnose. Never recommend risky treatment.
        Do not delay emergency services.
        """

        with st.spinner("Preparing first aid guidance..."):
            result = ask_ai(prompt)

        st.markdown("### First Aid Instructions")
        st.write(result)

# ==========================================
# 11. EMERGENCY CHECKLIST
# ==========================================

elif page == "Emergency Checklist":

    st.subheader("🎒 Emergency Preparedness Checklist")

    st.write("Select the items you have already prepared.")

    items = [
        "Drinking water",
        "First aid kit",
        "Flashlight",
        "Extra batteries",
        "Mobile phone",
        "Power bank",
        "Important documents",
        "Emergency food",
        "Necessary medicines",
        "Warm clothes",
        "Whistle",
        "Emergency contact list"
    ]

    completed = []

    for item in items:
        if st.checkbox(item, key=f"check_{item}"):
            completed.append(item)

    total = len(items)
    done = len(completed)

    progress = done / total

    st.progress(progress)

    st.metric(
        "Prepared Items",
        f"{done}/{total}"
    )

    if done == total:
        st.success("Your checklist is complete!")

    else:
        st.info(f"{total - done} items are still remaining.")

    checklist_text = "LifeGuard AI Emergency Checklist\n\n"

    for item in items:
        status = "Prepared" if item in completed else "Not Prepared"
        checklist_text += f"{item}: {status}\n"

    st.download_button(
        "Download Checklist",
        checklist_text,
        file_name="emergency_checklist.txt",
        mime="text/plain"
    )

# ==========================================
# 12. EMERGENCY REPORT
# ==========================================

elif page == "Emergency Report":

    st.subheader("📄 Emergency Report Generator")

    report_location = st.text_input(
        "Report Location",
        key="report_location"
    )

    incident = st.text_area(
        "Incident Description",
        key="incident_description"
    )

    if st.button("Generate Emergency Report"):

        if not incident.strip():
            st.warning("Please enter incident details.")

        else:
            prompt = f"""
            Create a structured emergency incident report.

            Location: {report_location}
            Incident: {incident}

            Include:
            1. Report title.
            2. Incident summary.
            3. Potential safety concerns.
            4. Recommended precautions.
            5. Suggested follow-up actions.

            Clearly label this as an AI-generated preliminary report.
            Do not invent facts, injuries, casualties or official findings.
            """

            with st.spinner("Generating report..."):
                report = ask_ai(prompt)

            st.markdown("### Generated Report")
            st.write(report)

            st.download_button(
                "Download Emergency Report",
                report,
                file_name="LifeGuard_Emergency_Report.txt",
                mime="text/plain"
            )

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.caption(
    "LifeGuard AI | Powered by Groq + Streamlit | "
    "Educational emergency preparedness platform. "
    "Always follow official emergency instructions."
)
