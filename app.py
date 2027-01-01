st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

/* Main Headings */
h1, h2, h3, h4 {
    color: #123456 !important;
    font-weight: 700 !important;
}

/* Paragraph and Text */
p, label, span {
    color: #263747;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #DCE5EF;
    box-shadow: 0 3px 10px rgba(0,0,0,0.05);
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #087F8C !important;
    font-weight: bold;
}

/* Buttons */
.stButton > button {
    background-color: #087F8C;
    color: white !important;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #05616B;
    color: white !important;
}

/* Input Fields */
.stTextInput input,
.stTextArea textarea {
    background-color: white;
    color: #172B4D !important;
    border-radius: 8px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #E8F0F8;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)
