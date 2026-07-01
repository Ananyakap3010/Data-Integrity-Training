# utils/theme.py

import streamlit as st


def load_theme():
    st.markdown("""
    <style>

    /* ===========================
       Global Theme
    ============================ */

    :root{
        --primary:#b0005b;
        --primary-light:#e8639f;
        --background:#fff7fb;
        --surface:#ffffff;
        --border:#f5bfd7;
        --text:#4a1732;
        --muted:#7a1145;
        --success:#4CAF50;
        --warning:#ffb703;
        --danger:#ef476f;
    }

    .stApp{
        background:linear-gradient(
            135deg,
            #fff8fc 0%,
            #fff2f8 50%,
            #fff8fc 100%
        );
        color:var(--text);
    }

    /* ===========================
       Headers
    ============================ */

    h1,h2,h3,h4,h5,h6{
        color:var(--primary);
        font-weight:700;
    }

    p,li{
        color:var(--text);
    }

    /* ===========================
       Glass Cards
    ============================ */

    .glass-card{
        background:rgba(255,255,255,.65);
        backdrop-filter:blur(10px);
        border:1px solid var(--border);
        border-radius:18px;
        padding:22px;
        margin-bottom:18px;
        box-shadow:0 8px 22px rgba(176,0,91,.08);
        transition:.25s;
    }

    .glass-card:hover{
        transform:translateY(-3px);
        box-shadow:0 12px 28px rgba(176,0,91,.12);
    }

    /* ===========================
       Buttons
    ============================ */

    .stButton>button{
        width:100%;
        border:none;
        border-radius:12px;
        padding:.65rem;
        font-weight:600;
        background:linear-gradient(
            135deg,
            var(--primary),
            var(--primary-light)
        );
        color:white;
        transition:.2s;
    }

    .stButton>button:hover{
        transform:translateY(-2px);
        box-shadow:0 8px 20px rgba(176,0,91,.25);
    }

    /* ===========================
       Inputs
    ============================ */

    .stTextInput input,
    .stSelectbox div[data-baseweb="select"],
    .stTextArea textarea{
        border-radius:12px;
        border:1px solid var(--border);
    }

    /* ===========================
       Expander
    ============================ */

    .streamlit-expanderHeader{
        font-weight:600;
        color:var(--primary);
    }

    /* ===========================
       Metric Cards
    ============================ */

    div[data-testid="metric-container"]{
        border-radius:16px;
        border:1px solid var(--border);
        background:white;
        padding:14px;
        box-shadow:0 6px 16px rgba(176,0,91,.08);
    }

    /* ===========================
       Success / Warning
    ============================ */

    .stSuccess{
        border-radius:12px;
    }

    .stWarning{
        border-radius:12px;
    }

    .stError{
        border-radius:12px;
    }

    .stInfo{
        border-radius:12px;
    }

    /* ===========================
       Divider
    ============================ */

    hr{
        border-color:#f3d4e4;
    }

    </style>
    """, unsafe_allow_html=True)