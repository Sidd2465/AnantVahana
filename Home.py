"""
====================================================================================
 PRIMAUROS TECHNOLOGIES  |  ANANTVAHANA™
 AI-Powered Digital Twin Enabled Industrial EV Fleet Intelligence Platform
 ------------------------------------------------------------------------
 Home.py  -  Fleet Command Center (Homepage)

 Run with:
     streamlit run Home.py
====================================================================================
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import base64
import os

# ====================================================================================
# PAGE CONFIGURATION
# ====================================================================================
st.set_page_config(
    page_title="AnantVahana | Fleet Command Center",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ====================================================================================
# DESIGN TOKENS  (Primauros Brand Palette)
# ====================================================================================
COLORS = {
    "primary_blue": "#1E5FFF",
    "deep_navy": "#0A1128",
    "navy_panel": "#0F1B3D",
    "metallic_silver": "#B9C2D0",
    "white": "#F5F7FA",
    "dark_slate": "#141B2D",
    "success": "#1FAE7A",
    "warning": "#F5A623",
    "critical": "#E23E4E",
    "muted": "#8792A8",
    "border": "rgba(185, 194, 208, 0.14)",
}

# ====================================================================================
# ASSET HELPERS
# ====================================================================================
@st.cache_data(show_spinner=False)
def load_base64_image(path: str) -> str:
    """Read an image from disk and return its base64 string ('' if missing)."""
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


logo_b64 = load_base64_image("assets/logo/logo.png")
illustration_b64 = load_base64_image("assets/images/illustration.png")

# ====================================================================================
# GLOBAL CSS INJECTION — OVERRIDE DEFAULT STREAMLIT LOOK
# ====================================================================================
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    /* ---------- App Background ---------- */
    .stApp {{
        background: radial-gradient(circle at 15% 0%, #0F1B3D 0%, {COLORS['deep_navy']} 45%, #060912 100%);
        color: {COLORS['white']};
    }}

    /* Hide default streamlit chrome */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    div[data-testid="stDecoration"] {{display: none;}}

    .block-container {{
        padding-top: 1.6rem;
        padding-bottom: 3rem;
        max-width: 1440px;
    }}

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0B1130 0%, #060A18 100%);
        border-right: 1px solid {COLORS['border']};
    }}
    section[data-testid="stSidebar"] .block-container {{
        padding-top: 1.2rem;
    }}

    /* ---------- Scrollbar ---------- */
    ::-webkit-scrollbar {{ width: 8px; height: 8px; }}
    ::-webkit-scrollbar-track {{ background: transparent; }}
    ::-webkit-scrollbar-thumb {{ background: rgba(185,194,208,0.25); border-radius: 8px; }}

    /* ---------- Glass Card ---------- */
    .glass-card {{
        background: linear-gradient(145deg, rgba(255,255,255,0.045), rgba(255,255,255,0.015));
        border: 1px solid {COLORS['border']};
        border-radius: 16px;
        padding: 22px 24px;
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
        transition: border-color 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
    }}
    .glass-card:hover {{
        border-color: rgba(30, 95, 255, 0.45);
        box-shadow: 0 8px 32px rgba(30,95,255,0.14);
        transform: translateY(-2px);
    }}

    /* Chart containers: equalize columns so chart cards match height */
    div[data-testid="stHorizontalBlock"] {{ align-items: stretch; }}

    /* ---------- Hero Section ---------- */
    .hero-wrap {{
        background: linear-gradient(120deg, rgba(30,95,255,0.16) 0%, rgba(15,27,61,0.4) 60%, rgba(10,17,40,0.1) 100%);
        border: 1px solid {COLORS['border']};
        border-radius: 22px;
        padding: 42px 44px;
        margin-bottom: 28px;
        position: relative;
        overflow: hidden;
    }}
    .hero-wrap::after {{
        content: "";
        position: absolute;
        top: -60px; right: -60px;
        width: 300px; height: 300px;
        background: radial-gradient(circle, rgba(30,95,255,0.35) 0%, transparent 70%);
        border-radius: 50%;
    }}
    .hero-grid {{
        display: grid;
        grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr);   /* image ≈ 38% */
        gap: 40px;
        align-items: center;
    }}
    .hero-copy {{ max-width: 100%; }}
    .hero-image-wrap {{
        position: relative;
        border-radius: 24px;
        padding: 16px;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0 24px 60px rgba(30,95,255,0.18), inset 0 0 40px rgba(30,95,255,0.05);
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 300px;
        z-index: 1;
    }}
    .hero-image-wrap::before {{
        content: "";
        position: absolute;
        inset: -20px;
        border-radius: 32px;
        background: radial-gradient(circle at 50% 50%, rgba(30,95,255,0.22), transparent 65%);
        pointer-events: none;
        z-index: 0;
    }}
    .hero-image-wrap img {{
        width: 100%;
        height: auto;
        max-height: 340px;
        border-radius: 16px;
        object-fit: contain;
        position: relative;
        z-index: 1;
        filter: drop-shadow(0 12px 28px rgba(30,95,255,0.25));
    }}
    .hero-badge {{
        display: inline-block;
        background: rgba(30,95,255,0.14);
        border: 1px solid rgba(30,95,255,0.4);
        color: #7FA6FF;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        padding: 6px 15px;
        border-radius: 20px;
        margin-bottom: 20px;
    }}
    .hero-title {{
        font-size: 52px;
        font-weight: 800;
        letter-spacing: -1px;
        line-height: 1.05;
        margin: 0;
        background: linear-gradient(90deg, #FFFFFF 30%, #9FB8FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero-sub {{
        font-size: 16px;
        color: {COLORS['metallic_silver']};
        margin-top: 16px;
        font-weight: 400;
        max-width: 640px;
        line-height: 1.65;
    }}
    .hero-meta {{
        margin-top: 28px;
        padding-top: 20px;
        border-top: 1px solid rgba(185,194,208,0.12);
        display: flex;
        flex-wrap: wrap;
        gap: 12px 28px;
        font-size: 12.5px;
        color: {COLORS['muted']};
    }}
    .hero-meta span b {{ color: {COLORS['white']}; font-weight: 600; }}
    @media (max-width: 980px) {{
        .hero-grid {{ grid-template-columns: 1fr; }}
        .hero-image-wrap {{ min-height: 240px; }}
        .hero-title {{ font-size: 38px; }}
    }}
    @media (max-width: 720px) {{
        .hero-wrap {{ padding: 28px 24px; }}
        .hero-meta {{ gap: 12px; }}
    }}

    /* ---------- Section Titles ---------- */
    .section-title {{
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 1.6px;
        text-transform: uppercase;
        color: {COLORS['metallic_silver']};
        margin: 34px 0 16px 2px;
        display: flex;
        align-items: center;
        gap: 8px;
    }}
    .section-title::before {{
        content: "";
        width: 3px; height: 14px;
        background: {COLORS['primary_blue']};
        border-radius: 2px;
        display: inline-block;
        box-shadow: 0 0 8px rgba(30,95,255,0.6);
    }}

    /* ---------- KPI Card ---------- */
    .kpi-card {{
        display: flex;
        flex-direction: column;
        min-height: 178px;                 /* identical height across all KPI cards */
        height: 100%;
    }}
    .kpi-icon {{
        font-size: 20px;
        width: 42px; height: 42px;
        border-radius: 12px;
        display: flex; align-items: center; justify-content: center;
        background: rgba(30,95,255,0.14);
        border: 1px solid rgba(30,95,255,0.22);
        margin-bottom: 14px;
        flex-shrink: 0;
    }}
    .kpi-value {{
        font-size: 28px;
        font-weight: 800;
        color: {COLORS['white']};
        line-height: 1.1;
        letter-spacing: -0.4px;
    }}
    .kpi-label {{
        font-size: 12px;
        color: {COLORS['muted']};
        margin-top: 5px;
        font-weight: 500;
        letter-spacing: 0.2px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }}
    .kpi-trend {{
        font-size: 11.5px;
        font-weight: 600;
        margin-top: auto;                  /* pins trend chip to card bottom */
        padding-top: 10px;
        align-self: flex-start;
    }}
    .kpi-trend span {{
        display: inline-block;
        padding: 3px 9px;
        border-radius: 8px;
    }}
    .trend-up span {{ color: {COLORS['success']}; background: rgba(31,174,122,0.12); }}
    .trend-down span {{ color: {COLORS['critical']}; background: rgba(226,62,78,0.12); }}
    .trend-flat span {{ color: {COLORS['warning']}; background: rgba(245,166,35,0.12); }}

    /* ---------- Chart Card ---------- */
    .chart-card {{
        background: linear-gradient(145deg, rgba(255,255,255,0.045), rgba(255,255,255,0.015));
        border: 1px solid {COLORS['border']};
        border-radius: 16px;
        padding: 20px 22px 8px 22px;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
        margin-bottom: 4px;
    }}
    .chart-title {{
        font-weight: 700;
        font-size: 14.5px;
        color: {COLORS['white']};
        margin-bottom: 2px;
    }}
    .chart-subtitle {{
        font-size: 11.5px;
        color: {COLORS['muted']};
        margin-bottom: 8px;
    }}

    /* ---------- AI Recommendation Card ---------- */
    .ai-card {{
        background: linear-gradient(120deg, rgba(30,95,255,0.18), rgba(15,27,61,0.35));
        border: 1px solid rgba(30,95,255,0.35);
        border-radius: 18px;
        padding: 26px 28px;
        position: relative;
        overflow: hidden;
    }}
    .ai-card::after {{
        content: "";
        position: absolute;
        top: -80px; right: -80px;
        width: 240px; height: 240px;
        background: radial-gradient(circle, rgba(30,95,255,0.28) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
    }}
    .ai-top-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 16px;
    }}
    .ai-tag {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(30,95,255,0.25);
        color: #9FC1FF;
        font-size: 11.5px;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        padding: 5px 12px;
        border-radius: 20px;
    }}
    .ai-confidence-badge {{
        display: inline-flex;
        align-items: center;
        gap: 7px;
        background: rgba(31,174,122,0.14);
        border: 1px solid rgba(31,174,122,0.4);
        color: {COLORS['success']};
        font-size: 11.5px;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        padding: 5px 13px;
        border-radius: 20px;
        box-shadow: 0 0 14px rgba(31,174,122,0.15);
    }}
    .ai-confidence-badge::before {{
        content: "";
        width: 7px; height: 7px;
        border-radius: 50%;
        background: {COLORS['success']};
        box-shadow: 0 0 8px {COLORS['success']};
    }}
    .ai-headline {{
        font-size: 19px;
        font-weight: 700;
        color: {COLORS['white']};
        margin-bottom: 8px;
        letter-spacing: -0.2px;
    }}
    .ai-detail {{
        font-size: 13.5px;
        color: {COLORS['metallic_silver']};
        line-height: 1.65;
        max-width: 860px;
    }}
    .ai-action-callout {{
        margin-top: 16px;
        background: rgba(245,166,35,0.09);
        border-left: 3px solid {COLORS['warning']};
        border-radius: 0 12px 12px 0;
        padding: 13px 18px;
        font-size: 13px;
        color: {COLORS['white']};
        line-height: 1.55;
        max-width: 860px;
    }}
    .ai-action-callout b {{ color: {COLORS['warning']}; letter-spacing: 0.5px; }}
    .ai-meta {{
        margin-top: 16px;
        font-size: 12px;
        color: {COLORS['muted']};
    }}

    /* ---------- Badges for severity ---------- */
    .badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 11px;
        border-radius: 20px;
        font-size: 11.5px;
        font-weight: 700;
        letter-spacing: 0.3px;
        white-space: nowrap;
    }}
    .badge::before {{
        content: "";
        width: 6px; height: 6px;
        border-radius: 50%;
        background: currentColor;
    }}
    .badge-critical {{ background: rgba(226,62,78,0.14); color: {COLORS['critical']}; border: 1px solid rgba(226,62,78,0.3); }}
    .badge-warning {{ background: rgba(245,166,35,0.14); color: {COLORS['warning']}; border: 1px solid rgba(245,166,35,0.3); }}
    .badge-success {{ background: rgba(31,174,122,0.14); color: {COLORS['success']}; border: 1px solid rgba(31,174,122,0.3); }}
    .badge-info {{ background: rgba(30,95,255,0.14); color: #7FA6FF; border: 1px solid rgba(30,95,255,0.3); }}

    /* ---------- Alerts rows ---------- */
    .alert-row {{
        display: grid;
        grid-template-columns: 90px 90px 1fr 130px;
        gap: 14px;
        align-items: center;
        padding: 11px 12px;
        border-radius: 10px;
        border-bottom: 1px solid rgba(185,194,208,0.07);
        transition: background 0.15s ease;
    }}
    .alert-row:last-child {{ border-bottom: none; }}
    .alert-row:hover {{ background: rgba(30,95,255,0.06); }}
    .alert-header {{
        display: grid;
        grid-template-columns: 90px 90px 1fr 130px;
        gap: 14px;
        padding: 4px 12px 10px 12px;
        border-bottom: 1px solid {COLORS['border']};
        color: {COLORS['muted']};
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.2px;
        text-transform: uppercase;
    }}
    .alert-time {{ font-size: 12.5px; color: {COLORS['muted']}; font-family: 'JetBrains Mono', monospace; }}
    .alert-vehicle {{ font-size: 13px; font-weight: 700; color: {COLORS['white']}; font-family: 'JetBrains Mono', monospace; }}
    .alert-text {{ font-size: 13px; color: {COLORS['metallic_silver']}; }}
    @media (max-width: 720px) {{
        .alert-row, .alert-header {{ grid-template-columns: 70px 70px 1fr 100px; gap: 8px; }}
    }}

    /* ---------- Sidebar Nav Brand ---------- */
    .nav-brand {{
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 14px 6px 20px 6px;
        border-bottom: 1px solid {COLORS['border']};
        margin-bottom: 16px;
    }}
    .nav-brand-logo img {{
        width: 52px;
        height: 52px;
        object-fit: contain;
        border-radius: 14px;
        background: rgba(30,95,255,0.10);
        border: 1px solid rgba(30,95,255,0.25);
        padding: 7px;
        box-shadow: 0 0 18px rgba(30,95,255,0.18);
    }}
    .nav-brand-name {{
        font-size: 17px;
        font-weight: 800;
        letter-spacing: 1.6px;
        color: {COLORS['white']};
        line-height: 1.1;
        margin: 0;
    }}
    .nav-brand-tag {{
        font-size: 10.5px;
        color: {COLORS['muted']};
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-top: 4px;
    }}

    /* ---------- Streamlit radio -> premium nav look ---------- */
    section[data-testid="stSidebar"] div[role="radiogroup"] {{
        gap: 3px;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label {{
        background: transparent;
        border-radius: 10px;
        padding: 9px 12px;
        margin: 0;
        width: 100%;
        border: 1px solid transparent;
        transition: background 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
        cursor: pointer;
    }}
    /* hide the native radio circle */
    section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {{
        display: none;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label p {{
        color: {COLORS['muted']};
        font-size: 13.5px;
        font-weight: 500;
        transition: color 0.18s ease;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
        background: rgba(255,255,255,0.05);
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover p {{
        color: {COLORS['metallic_silver']};
    }}
    /* ACTIVE nav item: blue rounded background + glow */
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
        background: linear-gradient(90deg, rgba(30,95,255,0.28), rgba(30,95,255,0.12));
        border: 1px solid rgba(30,95,255,0.45);
        box-shadow: 0 0 16px rgba(30,95,255,0.25), inset 0 0 12px rgba(30,95,255,0.08);
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {{
        color: {COLORS['white']};
        font-weight: 600;
    }}

    /* ---------- System Status Panel ---------- */
    .status-panel {{
        background: rgba(255,255,255,0.03);
        border: 1px solid {COLORS['border']};
        border-radius: 14px;
        padding: 14px 16px;
        margin-top: 6px;
    }}
    .status-panel-title {{
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        color: {COLORS['metallic_silver']};
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 7px;
    }}
    .status-row {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 12px;
        color: {COLORS['muted']};
        padding: 5px 0;
        border-bottom: 1px solid rgba(185,194,208,0.06);
    }}
    .status-row:last-child {{ border-bottom: none; }}
    .status-ok {{
        color: {COLORS['success']};
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 11.5px;
    }}
    .status-ok::before {{
        content: "";
        width: 7px; height: 7px;
        border-radius: 50%;
        background: {COLORS['success']};
        box-shadow: 0 0 7px {COLORS['success']};
        animation: pulse 2.2s ease-in-out infinite;
    }}
    @keyframes pulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.45; }}
    }}
    .status-value {{
        color: {COLORS['white']};
        font-weight: 600;
        font-size: 11.5px;
        font-family: 'JetBrains Mono', monospace;
    }}

    /* Dataframe styling */
    div[data-testid="stDataFrame"] {{
        border-radius: 14px;
        overflow: hidden;
        border: 1px solid {COLORS['border']};
    }}

    hr {{ border-color: {COLORS['border']}; }}

    .footer-note {{
        text-align: center;
        color: {COLORS['muted']};
        font-size: 11.5px;
        margin-top: 44px;
        letter-spacing: 0.4px;
    }}
</style>
""", unsafe_allow_html=True)

# ====================================================================================
# DUMMY DATA GENERATION  (deterministic seed for stable demo)
# ====================================================================================
rng = np.random.default_rng(42)

TOTAL_VEHICLES = 128
CHARGING_NOW = 34
MAINTENANCE_NOW = 9
FLEET_HEALTH = 91.4
AVG_SOH = 87.2
FLEET_EFFICIENCY = 94.8

# Fleet health trend (last 30 days)
dates_30 = [datetime.now() - timedelta(days=i) for i in range(29, -1, -1)]
health_trend = np.clip(88 + np.cumsum(rng.normal(0.05, 0.6, size=30)), 82, 97)

# Battery SOH distribution across fleet
soh_values = np.clip(rng.normal(87, 6, size=TOTAL_VEHICLES), 55, 100)

# Charging status breakdown
charging_status_df = pd.DataFrame({
    "Status": ["Charging", "Idle / Parked", "In Transit", "Fault"],
    "Count": [34, 61, 28, 5],
})

# Vehicle operational status
vehicle_status_df = pd.DataFrame({
    "Status": ["Operational", "Charging", "Under Maintenance", "Out of Service"],
    "Count": [96, 34, 9, 3],
})

# Recent alerts table
alert_rows = [
    {"Time": "08:41 AM", "Vehicle": "EV-104", "Alert": "Low State of Health (SOH 71%)", "Severity": "Critical"},
    {"Time": "08:22 AM", "Vehicle": "EV-077", "Alert": "High Battery Temperature (46°C)", "Severity": "Warning"},
    {"Time": "07:58 AM", "Vehicle": "EV-019", "Alert": "Charging Complete", "Severity": "Success"},
    {"Time": "07:33 AM", "Vehicle": "EV-052", "Alert": "Maintenance Due — 500km Service Interval", "Severity": "Warning"},
    {"Time": "07:10 AM", "Vehicle": "EV-091", "Alert": "Predictive Fault: Cell Imbalance Detected", "Severity": "Critical"},
    {"Time": "06:47 AM", "Vehicle": "EV-063", "Alert": "Charging Complete", "Severity": "Success"},
    {"Time": "06:12 AM", "Vehicle": "EV-008", "Alert": "Geofence Exit Detected", "Severity": "Info"},
]
alerts_df = pd.DataFrame(alert_rows)

BADGE_MAP = {
    "Critical": "badge-critical",
    "Warning": "badge-warning",
    "Success": "badge-success",
    "Info": "badge-info",
}

# ====================================================================================
# SIDEBAR — BRAND + NAVIGATION + SYSTEM STATUS
# ====================================================================================
with st.sidebar:
    # ---- Brand: Primauros wing logo + name + tagline ----
    logo_html = (
        f'<img src="data:image/png;base64,{logo_b64}" alt="Primauros wing logo" />'
        if logo_b64 else
        f'<div style="width:52px;height:52px;border-radius:14px;background:rgba(30,95,255,0.14);'
        f'display:flex;align-items:center;justify-content:center;font-size:22px;">⚡</div>'
    )
    st.markdown(
        f"""
        <div class="nav-brand">
            <div class="nav-brand-logo">{logo_html}</div>
            <div>
                <div class="nav-brand-name">PRIMAUROS</div>
                <div class="nav-brand-tag">Above and Beyond</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ---- Navigation (active item highlighted via CSS :has(input:checked)) ----
    nav_choice = st.radio(
        "Navigation",
        [
            "🏠  Fleet Command Center",
            "🚗  Vehicle Digital Twin",
            "🔋  Battery Intelligence",
            "🛠  Predictive Maintenance",
            "🤖  Fleet Decision AI",
            "🌱  Sustainability Analytics",
            "⚙  Settings",
            "ℹ  About",
        ],
        label_visibility="collapsed",
    )
    # Persist nav selection to session state so pages render in main area (not sidebar)
    st.session_state['selected_nav'] = nav_choice
    st.markdown("<hr>", unsafe_allow_html=True)

    # ---- Expanded System Status Panel ----
    st.markdown(f"""
    <div class="status-panel">
        <div class="status-panel-title">🖥 System Status</div>
        <div class="status-row"><span>Backend</span><span class="status-ok">Operational</span></div>
        <div class="status-row"><span>Database</span><span class="status-ok">Connected</span></div>
        <div class="status-row"><span>API Gateway</span><span class="status-ok">Healthy</span></div>
        <div class="status-row"><span>Digital Twin Engine</span><span class="status-ok">Live Sync</span></div>
        <div class="status-row"><span>AI Inference Engine</span><span class="status-ok">Active</span></div>
        <div class="status-row"><span>Last Sync</span><span class="status-value">{datetime.now().strftime('%H:%M:%S')}</span></div>
        <div class="status-row"><span>Latency</span><span class="status-value">42 ms</span></div>
    </div>
    """, unsafe_allow_html=True)

# ====================================================================================
# HERO SECTION
# ====================================================================================
# If the user selected the Vehicle Digital Twin in the sidebar, load that page
if isinstance(st.session_state.get('selected_nav'), str) and "Vehicle Digital Twin" in st.session_state['selected_nav']:
    with st.spinner("Initializing digital twin..."):
        try:
            dt_path = os.path.join(os.getcwd(), "DigitalTwin.py")
            if os.path.exists(dt_path):
                import runpy
                runpy.run_path(dt_path, run_name="__main__")
            else:
                st.warning("DigitalTwin.py not found in the project root.")
        except Exception as _err:
            st.error(f"Unable to load DigitalTwin.py: {_err}")
    st.stop()

hero_image_html = (
    f'<img src="data:image/png;base64,{illustration_b64}" alt="Enterprise digital twin illustration" />'
    if illustration_b64 else
    f'<div style="color:{COLORS["muted"]}; font-size:13px;">Illustration not found — place it at assets/images/illustration.png</div>'
)

st.markdown(f"""
<div class="hero-wrap">
    <div class="hero-grid">
        <div class="hero-copy">
            <div class="hero-badge">Primauros Technologies · Enterprise Platform</div>
            <div class="hero-title">AnantVahana™</div>
            <div class="hero-sub">
                Digital Twin Platform for Industrial EV Fleet Intelligence — unifying real-time telemetry,
                AI-driven predictive maintenance, and battery health analytics into a single command surface
                for enterprise electric fleet operations.
            </div>
            <div class="hero-meta">
                <span>Fleet Size: <b>{TOTAL_VEHICLES} Vehicles</b></span>
                <span>Region: <b>North Zone — Plant Cluster 4</b></span>
                <span>Session: <b>{datetime.now().strftime('%d %b %Y, %H:%M')}</b></span>
            </div>
        </div>
        <div class="hero-image-wrap">
            {hero_image_html}
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ====================================================================================
# KPI CARDS
# ====================================================================================
st.markdown('<div class="section-title">Fleet Overview</div>', unsafe_allow_html=True)

kpi_cols = st.columns(6, gap="medium")

kpi_data = [
    ("🩺", "Fleet Health Score", f"{FLEET_HEALTH}%", "+1.2% vs last week", "up"),
    ("🚘", "Total Vehicles", f"{TOTAL_VEHICLES}", "+3 this month", "up"),
    ("⚡", "Vehicles Charging", f"{CHARGING_NOW}", "Live", "flat"),
    ("🛠", "Under Maintenance", f"{MAINTENANCE_NOW}", "+2 vs yesterday", "down"),
    ("🔋", "Avg Battery SOH", f"{AVG_SOH}%", "-0.4% vs last week", "down"),
    ("📈", "Fleet Efficiency", f"{FLEET_EFFICIENCY}%", "+0.8% vs last week", "up"),
]

trend_icon = {"up": "▲", "down": "▼", "flat": "●"}

for col, (icon, label, value, trend_text, trend_dir) in zip(kpi_cols, kpi_data):
    with col:
        st.markdown(f"""
        <div class="glass-card kpi-card">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-label" title="{label}">{label}</div>
            <div class="kpi-trend trend-{trend_dir}"><span>{trend_icon[trend_dir]} {trend_text}</span></div>
        </div>
        """, unsafe_allow_html=True)

# ====================================================================================
# CHARTS SECTION
# ====================================================================================
st.markdown('<div class="section-title">Fleet Analytics</div>', unsafe_allow_html=True)


# ---- Common Plotly layout template ----
def apply_dark_theme(fig, height=320):
    fig.update_layout(
        height=height,
        margin=dict(l=12, r=12, t=16, b=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLORS["metallic_silver"], family="Inter", size=12),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(showgrid=False, zeroline=False, color=COLORS["muted"]),
        yaxis=dict(showgrid=True, gridcolor="rgba(185,194,208,0.08)", zeroline=False, color=COLORS["muted"]),
        hoverlabel=dict(bgcolor=COLORS["navy_panel"], bordercolor=COLORS["primary_blue"],
                        font=dict(color=COLORS["white"], family="Inter", size=12)),
    )
    return fig


def chart_header(title: str, subtitle: str = ""):
    sub = f'<div class="chart-subtitle">{subtitle}</div>' if subtitle else ""
    st.markdown(f'<div class="chart-card"><div class="chart-title">{title}</div>{sub}</div>',
                unsafe_allow_html=True)


chart_row1_left, chart_row1_right = st.columns([1.4, 1], gap="medium")

with chart_row1_left:
    with st.container(border=True):
        st.markdown(f"<div class='chart-title'>Fleet Health Trend (30 Days)</div>"
                    f"<div class='chart-subtitle'>Composite health index across all digital twins</div>",
                    unsafe_allow_html=True)
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=dates_30, y=health_trend,
            mode="lines",
            line=dict(color=COLORS["primary_blue"], width=2.5, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(30,95,255,0.12)",
            name="Fleet Health Score",
        ))
        fig_trend.update_yaxes(range=[75, 100], title_text="Health Score (%)")
        apply_dark_theme(fig_trend, height=300)
        st.plotly_chart(fig_trend, use_container_width=True, config={"displayModeBar": False})

with chart_row1_right:
    with st.container(border=True):
        st.markdown(f"<div class='chart-title'>Vehicle Status Breakdown</div>"
                    f"<div class='chart-subtitle'>Live operational distribution</div>",
                    unsafe_allow_html=True)
        fig_donut = go.Figure(data=[go.Pie(
            labels=vehicle_status_df["Status"],
            values=vehicle_status_df["Count"],
            hole=0.62,
            marker=dict(colors=[COLORS["success"], COLORS["primary_blue"], COLORS["warning"], COLORS["critical"]],
                        line=dict(color=COLORS["deep_navy"], width=2)),
            textinfo="none",
        )])
        fig_donut.add_annotation(
            text=f"<b>{TOTAL_VEHICLES}</b><br><span style='font-size:11px;color:{COLORS['muted']}'>Total Fleet</span>",
            showarrow=False, font=dict(size=20, color=COLORS["white"]),
        )
        apply_dark_theme(fig_donut, height=300)
        fig_donut.update_layout(legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.02))
        st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

chart_row2_left, chart_row2_right = st.columns([1, 1], gap="medium")

with chart_row2_left:
    with st.container(border=True):
        st.markdown(f"<div class='chart-title'>Battery SOH Distribution</div>"
                    f"<div class='chart-subtitle'>State of Health spread across {TOTAL_VEHICLES} vehicles</div>",
                    unsafe_allow_html=True)
        fig_hist = go.Figure(data=[go.Histogram(
            x=soh_values, nbinsx=20,
            marker=dict(color=COLORS["primary_blue"], line=dict(color=COLORS["deep_navy"], width=1)),
            opacity=0.9,
        )])
        fig_hist.update_xaxes(title_text="State of Health (%)")
        fig_hist.update_yaxes(title_text="Vehicle Count")
        apply_dark_theme(fig_hist, height=290)
        st.plotly_chart(fig_hist, use_container_width=True, config={"displayModeBar": False})

with chart_row2_right:
    with st.container(border=True):
        st.markdown(f"<div class='chart-title'>Charging Status</div>"
                    f"<div class='chart-subtitle'>Real-time charging infrastructure utilization</div>",
                    unsafe_allow_html=True)
        fig_bar = go.Figure(data=[go.Bar(
            x=charging_status_df["Status"], y=charging_status_df["Count"],
            marker=dict(
                color=[COLORS["primary_blue"], COLORS["metallic_silver"], COLORS["warning"], COLORS["critical"]],
            ),
            text=charging_status_df["Count"],
            textposition="outside",
        )])
        fig_bar.update_yaxes(title_text="Vehicle Count")
        apply_dark_theme(fig_bar, height=290)
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

# Style st.container(border=True) to match the glass-card look
st.markdown(f"""
<style>
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: linear-gradient(145deg, rgba(255,255,255,0.045), rgba(255,255,255,0.015));
        border: 1px solid {COLORS['border']} !important;
        border-radius: 16px !important;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
        transition: border-color 0.25s ease, box-shadow 0.25s ease;
        height: 100%;
    }}
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
        border-color: rgba(30, 95, 255, 0.45) !important;
        box-shadow: 0 8px 32px rgba(30,95,255,0.12);
    }}
    div[data-testid="stVerticalBlockBorderWrapper"] > div {{
        padding: 6px 8px;
    }}
</style>
""", unsafe_allow_html=True)

# ====================================================================================
# AI RECOMMENDATION SECTION
# ====================================================================================
st.markdown('<div class="section-title">Fleet Decision AI — Recommendation</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="ai-card">
    <div class="ai-top-row">
        <div class="ai-tag">🤖 AI Predictive Insight</div>
        <div class="ai-confidence-badge">High Confidence · 92.4%</div>
    </div>
    <div class="ai-headline">Vehicle EV-104 is predicted to require maintenance within the next 12 days.</div>
    <div class="ai-detail">
        Digital twin simulation combined with degradation modeling indicates accelerated cell imbalance
        and thermal drift on Battery Pack B.
    </div>
    <div class="ai-action-callout">
        <b>⚠ RECOMMENDED ACTION</b> &nbsp;—&nbsp; Schedule a diagnostic inspection at the nearest depot
        within <b>5 business days</b> to prevent unplanned downtime.
    </div>
    <div class="ai-meta">
        Source: Predictive Maintenance Engine v3.2 &nbsp;|&nbsp; Digital Twin ID: DT-EV104-B
        &nbsp;|&nbsp; Model: Degradation-LSTM Ensemble
    </div>
</div>
""", unsafe_allow_html=True)

# ====================================================================================
# RECENT ALERTS TABLE
# ====================================================================================
st.markdown('<div class="section-title">Recent Alerts</div>', unsafe_allow_html=True)

alert_rows_html = "".join(
    f'<div class="alert-row">'
    f'<span class="alert-time">{row["Time"]}</span>'
    f'<span class="alert-vehicle">{row["Vehicle"]}</span>'
    f'<span class="alert-text">{row["Alert"]}</span>'
    f'<span><span class="badge {BADGE_MAP[row["Severity"]]}">{row["Severity"]}</span></span>'
    f'</div>'
    for _, row in alerts_df.iterrows()
)

st.markdown(
    f'<div class="glass-card" style="padding: 18px 16px;">'
    f'<div class="alert-header">'
    f'<span>Time</span><span>Vehicle</span><span>Alert</span><span>Severity</span>'
    f'</div>'
    f'{alert_rows_html}'
    f'</div>',
    unsafe_allow_html=True,
)

# ====================================================================================
# FOOTER
# ====================================================================================
st.markdown(f"""
<div class="footer-note">
    AnantVahana™ Fleet Command Center &nbsp;·&nbsp; Primauros Technologies &nbsp;·&nbsp; "Above and Beyond"
    &nbsp;·&nbsp; All data shown is simulated for demonstration purposes.
</div>
""", unsafe_allow_html=True)
