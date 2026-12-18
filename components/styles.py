
import streamlit as st


def apply_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

        :root {
            color-scheme: dark;
        }

        html, body, .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background: #081426 !important;
            color: #E9D5FF !important;
            font-family: 'DM Sans', sans-serif !important;
        }

        [data-testid="stHeader"] {
            background: #081426 !important;
        }

        /* SIDEBAR */
        [data-testid="stSidebar"] {
            background: #102a4c !important;
            border-right: 1px solid #294866 !important;
        }

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #E9D5FF !important;
        }

        /* GENERAL TEXT */
        h1, h2, h3, h4, h5, h6,
        p, label, li {
            color: #E9D5FF !important;
        }

        [data-testid="stCaptionContainer"] * {
            color: #b9a9d4 !important;
        }

        /* HERO SECTION */
        .hero {
            background: linear-gradient(120deg, #102a4c, #1764a5, #0878ad) !important;
            padding: 38px;
            border-radius: 20px;
            margin-bottom: 28px;
            border: 1px solid #3475a7;
        }

        .hero h1 {
            color: #ffffff !important;
            font-family: 'Manrope', sans-serif !important;
        }

        .hero p {
            color: #e0efff !important;
        }

        .eyebrow {
            color: #9bd3ff !important;
        }

        /* STREAMLIT ALERTS - INFO, SUCCESS, WARNING, ERROR */
        [data-testid="stAlert"] {
            background: #142d4a !important;
            border: 1px solid #3475a7 !important;
            border-radius: 12px !important;
            color: #E9D5FF !important;
        }

        [data-testid="stAlert"] > div,
        [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
        [data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stAlert"] svg {
            background: transparent !important;
            color: #E9D5FF !important;
            fill: #E9D5FF !important;
        }

        /* FORMS AND CONTAINERS */
        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stForm"],
        [data-testid="stExpander"],
        [data-testid="stPopover"],
        [data-testid="stDialog"] {
            background-color: #10243d !important;
            border-color: #294866 !important;
            border-radius: 13px !important;
        }

        /* TEXT INPUTS */
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stNumberInput"] input,
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea {
            background: #172f4b !important;
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            border: 1px solid #527da3 !important;
            border-radius: 9px !important;
            caret-color: white !important;
        }

        input::placeholder,
        textarea::placeholder {
            color: #b9c8dc !important;
            -webkit-text-fill-color: #b9c8dc !important;
        }

        /* DROPDOWNS */
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] div[data-baseweb="select"] > div {
            background: #172f4b !important;
            color: white !important;
            border-color: #527da3 !important;
        }

        [data-baseweb="popover"],
        [data-baseweb="menu"],
        [role="listbox"],
        [role="option"] {
            background: #172f4b !important;
            color: white !important;
        }

        /* FILE UPLOADER */
        [data-testid="stFileUploader"],
        [data-testid="stFileUploader"] section,
        [data-testid="stFileUploader"] section > div {
            background: #122b48 !important;
            color: white !important;
            border-color: #477da5 !important;
        }

        [data-testid="stFileUploader"] * {
            color: #E9D5FF !important;
        }

        /* METRICS */
        [data-testid="stMetric"] {
            background: #132b49 !important;
            border: 1px solid #294866 !important;
            border-radius: 14px !important;
            padding: 18px !important;
        }

        [data-testid="stMetric"] * {
            color: #ffffff !important;
        }

        /* BUTTONS */
        .stButton button,
        .stFormSubmitButton button,
        .stDownloadButton button {
            background: linear-gradient(110deg, #1769aa, #1688c4) !important;
            color: white !important;
            border: 1px solid #3996cf !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
        }

        .stButton button:hover,
        .stFormSubmitButton button:hover,
        .stDownloadButton button:hover {
            background: #2198d5 !important;
            color: white !important;
        }

        /* TABLES */
        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            background: #10243d !important;
            color: white !important;
        }

        /* EXPANDERS */
        [data-testid="stExpander"] summary {
            background: #10243d !important;
            color: #E9D5FF !important;
        }

        /* TABS */
        button[data-baseweb="tab"] {
            color: #E9D5FF !important;
        }

        /* RADIO AND CHECKBOX */
        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {
            color: #E9D5FF !important;
        }

        /* CHARTS */
        [data-testid="stPlotlyChart"] {
            background: #10243d !important;
            border-radius: 12px !important;
            padding: 8px !important;
        }

        /* DIVIDERS */
        hr {
            border-color: #294866 !important;
        }

        /* SCROLLBAR */
        ::-webkit-scrollbar {
            width: 9px;
        }

        ::-webkit-scrollbar-track {
            background: #081426;
        }

        ::-webkit-scrollbar-thumb {
            background: #315779;
            border-radius: 10px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
