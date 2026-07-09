"""
====================================================================================
 PRIMAUROS TECHNOLOGIES  |  ANANTVAHANA™
 AI-Powered Digital Twin Enabled Industrial EV Fleet Intelligence Platform
 ------------------------------------------------------------------------
 Digital_Twin.py  -  Vehicle Digital Twin (Flagship Page)

 Run with:
     streamlit run Digital_Twin.py
====================================================================================
"""

import base64
import os
import time
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ====================================================================================
# PAGE CONFIGURATION
# ====================================================================================
st.set_page_config(
    page_title="AnantVahana | Vehicle Digital Twin — EV-104",
    page_icon="🛰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ====================================================================================
# DESIGN TOKENS  (Primauros Brand Palette — identical to homepage)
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
    "cyan": "#2FD4E7",
    "violet": "#8A7CFF",
}

VEHICLE_ID = "EV-104"
TWIN_ID = "DT-EV104-B"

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
suv_b64 = load_base64_image("assets/images/ev_suv.png")
twin_b64 = load_base64_image("assets/images/illustration.png")

# ====================================================================================
# GLOBAL CSS INJECTION  (same design system as homepage + twin-specific additions)
# NOTE: keep HTML indentation < 4 spaces inside st.markdown blocks and avoid blank
# lines inside HTML strings, or Streamlit's markdown parser renders them as code.
# ====================================================================================
st.markdown(f"""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');
  html, body, [class*="css"] {{ font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }}
  .stApp {{
    background: radial-gradient(circle at 15% 0%, #0F1B3D 0%, {COLORS['deep_navy']} 45%, #060912 100%);
    color: {COLORS['white']};
  }}
  #MainMenu {{visibility: hidden;}}
  footer {{visibility: hidden;}}
  header {{visibility: hidden;}}
  div[data-testid="stDecoration"] {{display: none;}}
  .block-container {{ padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1440px; }}
  section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #0B1130 0%, #060A18 100%);
    border-right: 1px solid {COLORS['border']};
  }}
  section[data-testid="stSidebar"] .block-container {{ padding-top: 1.2rem; }}
  ::-webkit-scrollbar {{ width: 8px; height: 8px; }}
  ::-webkit-scrollbar-track {{ background: transparent; }}
  ::-webkit-scrollbar-thumb {{ background: rgba(185,194,208,0.25); border-radius: 8px; }}
  /* ---------- Glass card ---------- */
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
  div[data-testid="stHorizontalBlock"] {{ align-items: stretch; }}
  /* ---------- Section titles ---------- */
  .section-title {{
    font-size: 13px; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase;
    color: {COLORS['metallic_silver']}; margin: 34px 0 16px 2px;
    display: flex; align-items: center; gap: 8px;
  }}
  .section-title::before {{
    content: ""; width: 3px; height: 14px; background: {COLORS['primary_blue']};
    border-radius: 2px; display: inline-block; box-shadow: 0 0 8px rgba(30,95,255,0.6);
  }}
  /* ---------- Live pulse dot ---------- */
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  @keyframes ringPulse {{
    0% {{ box-shadow: 0 0 0 0 rgba(31,174,122,0.45); }}
    70% {{ box-shadow: 0 0 0 9px rgba(31,174,122,0); }}
    100% {{ box-shadow: 0 0 0 0 rgba(31,174,122,0); }}
  }}
  .live-dot {{
    display: inline-block; width: 8px; height: 8px; border-radius: 50%;
    background: {COLORS['success']}; margin-right: 7px;
    animation: ringPulse 1.8s ease-out infinite;
  }}
  .live-dot-blue {{ background: {COLORS['primary_blue']}; animation: pulse 1.6s ease-in-out infinite;
    display:inline-block; width:8px; height:8px; border-radius:50%; margin-right:7px; }}
  /* ---------- Twin hero ---------- */
  .twin-hero {{
    background: linear-gradient(120deg, rgba(30,95,255,0.17) 0%, rgba(15,27,61,0.42) 55%, rgba(10,17,40,0.12) 100%);
    border: 1px solid {COLORS['border']};
    border-radius: 22px;
    padding: 34px 38px;
    margin-bottom: 10px;
    position: relative;
    overflow: hidden;
  }}
  .twin-hero::after {{
    content: ""; position: absolute; top: -70px; right: -70px; width: 320px; height: 320px;
    background: radial-gradient(circle, rgba(30,95,255,0.32) 0%, transparent 70%);
    border-radius: 50%; pointer-events: none;
  }}
  .twin-hero-grid {{
    display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr);
    gap: 36px; align-items: center;
  }}
  .twin-breadcrumb {{
    font-size: 12px; color: {COLORS['muted']}; letter-spacing: 0.6px; margin-bottom: 14px;
  }}
  .twin-breadcrumb b {{ color: {COLORS['metallic_silver']}; font-weight: 600; }}
  .twin-title-row {{ display: flex; align-items: center; flex-wrap: wrap; gap: 16px; }}
  .twin-title {{
    font-size: 44px; font-weight: 800; letter-spacing: -1px; line-height: 1.05; margin: 0;
    background: linear-gradient(90deg, #FFFFFF 30%, #9FB8FF 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }}
  .twin-model {{ font-size: 13px; color: {COLORS['muted']}; margin-top: 6px; letter-spacing: 0.4px; }}
  .status-chip {{
    display: inline-flex; align-items: center; gap: 7px;
    padding: 6px 14px; border-radius: 20px;
    font-size: 11.5px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase;
    white-space: nowrap;
  }}
  .chip-online {{ background: rgba(31,174,122,0.13); color: {COLORS['success']}; border: 1px solid rgba(31,174,122,0.4); }}
  .chip-active {{ background: rgba(30,95,255,0.15); color: #7FA6FF; border: 1px solid rgba(30,95,255,0.4); }}
  .chip-live   {{ background: rgba(47,212,231,0.12); color: {COLORS['cyan']}; border: 1px solid rgba(47,212,231,0.35); }}
  .twin-meta {{
    margin-top: 24px; padding-top: 18px; border-top: 1px solid rgba(185,194,208,0.12);
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 14px 26px; font-size: 12px; color: {COLORS['muted']};
  }}
  .twin-meta-item b {{ display: block; color: {COLORS['white']}; font-size: 13.5px; font-weight: 600; margin-top: 3px; }}
  .twin-vehicle-wrap {{
    position: relative; border-radius: 24px; padding: 14px;
    background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 24px 60px rgba(30,95,255,0.18), inset 0 0 40px rgba(30,95,255,0.05);
    display: flex; align-items: center; justify-content: center; min-height: 280px; z-index: 1;
  }}
  .twin-vehicle-wrap::before {{
    content: ""; position: absolute; inset: -18px; border-radius: 32px;
    background: radial-gradient(circle at 50% 60%, rgba(30,95,255,0.22), transparent 65%);
    pointer-events: none; z-index: 0;
  }}
  .twin-vehicle-wrap img {{
    width: 100%; height: auto; max-height: 320px; border-radius: 16px; object-fit: contain;
    position: relative; z-index: 1; filter: drop-shadow(0 14px 30px rgba(30,95,255,0.28));
  }}
  .twin-scanline {{
    position: absolute; left: 8%; right: 8%; height: 2px; z-index: 2; border-radius: 2px;
    background: linear-gradient(90deg, transparent, rgba(47,212,231,0.85), transparent);
    animation: scan 3.4s ease-in-out infinite; pointer-events: none;
  }}
  @keyframes scan {{ 0%,100% {{ top: 16%; opacity: 0.0; }} 12% {{ opacity: 1; }} 50% {{ top: 82%; opacity: 1; }} 88% {{ opacity: 1; }} }}
  @media (max-width: 980px) {{
    .twin-hero-grid {{ grid-template-columns: 1fr; }}
    .twin-title {{ font-size: 34px; }}
  }}
  /* ---------- KPI cards ---------- */
  .kpi-card {{ display: flex; flex-direction: column; min-height: 152px; height: 100%; padding: 18px 20px; }}
  .kpi-top {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }}
  .kpi-icon {{
    font-size: 18px; width: 38px; height: 38px; border-radius: 11px;
    display: flex; align-items: center; justify-content: center;
    background: rgba(30,95,255,0.14); border: 1px solid rgba(30,95,255,0.22); flex-shrink: 0;
  }}
  .kpi-spark {{ font-size: 10px; color: {COLORS['muted']}; font-family: 'JetBrains Mono', monospace; }}
  .kpi-value {{ font-size: 26px; font-weight: 800; color: {COLORS['white']}; line-height: 1.1; letter-spacing: -0.4px;
    font-variant-numeric: tabular-nums; }}
  .kpi-unit {{ font-size: 13px; font-weight: 600; color: {COLORS['muted']}; margin-left: 3px; }}
  .kpi-label {{ font-size: 11.5px; color: {COLORS['muted']}; margin-top: 5px; font-weight: 500; letter-spacing: 0.2px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .kpi-bar {{ margin-top: auto; padding-top: 12px; }}
  .kpi-bar-track {{ height: 4px; border-radius: 4px; background: rgba(185,194,208,0.12); overflow: hidden; }}
  .kpi-bar-fill {{ height: 100%; border-radius: 4px; }}
  /* ---------- Chart card titles ---------- */
  .chart-title {{ font-weight: 700; font-size: 14px; color: {COLORS['white']}; margin-bottom: 1px; }}
  .chart-subtitle {{ font-size: 11px; color: {COLORS['muted']}; margin-bottom: 6px; }}
  /* ---------- Twin status card ---------- */
  .twin-status-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 14px;
  }}
  .tw-stat {{
    background: rgba(255,255,255,0.03); border: 1px solid {COLORS['border']};
    border-radius: 13px; padding: 15px 17px;
  }}
  .tw-stat-label {{ font-size: 10.5px; color: {COLORS['muted']}; letter-spacing: 1.1px; text-transform: uppercase; font-weight: 700; }}
  .tw-stat-value {{ font-size: 16px; font-weight: 700; color: {COLORS['white']}; margin-top: 7px;
    display: flex; align-items: center; font-variant-numeric: tabular-nums; }}
  .tw-ok {{ color: {COLORS['success']}; }}
  /* ---------- AI prediction ---------- */
  .ai-card {{
    background: linear-gradient(120deg, rgba(30,95,255,0.18), rgba(15,27,61,0.35));
    border: 1px solid rgba(30,95,255,0.35); border-radius: 18px;
    padding: 26px 28px; position: relative; overflow: hidden; height: 100%;
  }}
  .ai-card::after {{
    content: ""; position: absolute; top: -80px; right: -80px; width: 240px; height: 240px;
    background: radial-gradient(circle, rgba(30,95,255,0.28) 0%, transparent 70%);
    border-radius: 50%; pointer-events: none;
  }}
  .ai-top-row {{ display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px; margin-bottom: 16px; }}
  .ai-tag {{
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(30,95,255,0.25); color: #9FC1FF; font-size: 11.5px; font-weight: 700;
    letter-spacing: 1px; text-transform: uppercase; padding: 5px 12px; border-radius: 20px;
  }}
  .risk-badge {{
    display: inline-flex; align-items: center; gap: 7px;
    background: rgba(245,166,35,0.13); border: 1px solid rgba(245,166,35,0.42); color: {COLORS['warning']};
    font-size: 11.5px; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase;
    padding: 5px 13px; border-radius: 20px; box-shadow: 0 0 14px rgba(245,166,35,0.14);
  }}
  .ai-headline {{ font-size: 19px; font-weight: 700; color: {COLORS['white']}; margin-bottom: 8px; letter-spacing: -0.2px; }}
  .ai-detail {{ font-size: 13.5px; color: {COLORS['metallic_silver']}; line-height: 1.65; }}
  .ai-action-callout {{
    margin-top: 16px; background: rgba(245,166,35,0.09); border-left: 3px solid {COLORS['warning']};
    border-radius: 0 12px 12px 0; padding: 13px 18px; font-size: 13px; color: {COLORS['white']}; line-height: 1.55;
  }}
  .ai-action-callout b {{ color: {COLORS['warning']}; letter-spacing: 0.5px; }}
  .ai-impact-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 12px; margin-top: 18px; }}
  .ai-impact {{
    background: rgba(255,255,255,0.04); border: 1px solid {COLORS['border']};
    border-radius: 12px; padding: 13px 15px;
  }}
  .ai-impact-label {{ font-size: 10px; color: {COLORS['muted']}; letter-spacing: 1px; text-transform: uppercase; font-weight: 700; }}
  .ai-impact-value {{ font-size: 18px; font-weight: 800; color: {COLORS['white']}; margin-top: 5px; }}
  .ai-meta {{ margin-top: 16px; font-size: 11.5px; color: {COLORS['muted']}; }}
  /* ---------- Sensor table ---------- */
  .sensor-header, .sensor-row {{
    display: grid; grid-template-columns: 1.4fr 1fr 1.2fr 1.4fr; gap: 14px; align-items: center;
  }}
  .sensor-header {{
    padding: 4px 12px 10px 12px; border-bottom: 1px solid {COLORS['border']};
    color: {COLORS['muted']}; font-size: 11px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase;
  }}
  .sensor-row {{
    padding: 11px 12px; border-radius: 10px; border-bottom: 1px solid rgba(185,194,208,0.07);
    transition: background 0.15s ease;
  }}
  .sensor-row:last-child {{ border-bottom: none; }}
  .sensor-row:hover {{ background: rgba(30,95,255,0.06); }}
  .sensor-name {{ font-size: 13px; font-weight: 600; color: {COLORS['white']}; display: flex; align-items: center; gap: 9px; }}
  .sensor-reading {{ font-size: 12.5px; color: {COLORS['metallic_silver']}; font-family: 'JetBrains Mono', monospace; }}
  .pill {{
    display: inline-flex; align-items: center; gap: 6px; padding: 4px 11px; border-radius: 20px;
    font-size: 11px; font-weight: 700; letter-spacing: 0.3px; white-space: nowrap;
  }}
  .pill::before {{ content: ""; width: 6px; height: 6px; border-radius: 50%; background: currentColor; }}
  .pill-ok   {{ background: rgba(31,174,122,0.14); color: {COLORS['success']}; border: 1px solid rgba(31,174,122,0.3); }}
  .pill-warn {{ background: rgba(245,166,35,0.14); color: {COLORS['warning']}; border: 1px solid rgba(245,166,35,0.3); }}
  .pill-crit {{ background: rgba(226,62,78,0.14); color: {COLORS['critical']}; border: 1px solid rgba(226,62,78,0.3); }}
  .health-track {{ height: 6px; border-radius: 6px; background: rgba(185,194,208,0.12); overflow: hidden; width: 100%; }}
  .health-fill {{ height: 100%; border-radius: 6px; }}
  .health-num {{ font-size: 11px; color: {COLORS['muted']}; font-family: 'JetBrains Mono', monospace; margin-top: 4px; }}
  @media (max-width: 760px) {{
    .sensor-header, .sensor-row {{ grid-template-columns: 1.2fr 1fr 1fr; }}
    .sensor-col-health {{ display: none; }}
  }}
  /* ---------- Maintenance timeline ---------- */
  .timeline {{ position: relative; padding-left: 30px; }}
  .timeline::before {{
    content: ""; position: absolute; left: 9px; top: 6px; bottom: 6px; width: 2px;
    background: linear-gradient(180deg, rgba(31,174,122,0.6), rgba(30,95,255,0.5), rgba(245,166,35,0.55));
    border-radius: 2px;
  }}
  .tl-item {{ position: relative; padding: 0 0 22px 8px; }}
  .tl-item:last-child {{ padding-bottom: 4px; }}
  .tl-node {{
    position: absolute; left: -29px; top: 3px; width: 16px; height: 16px; border-radius: 50%;
    border: 3px solid {COLORS['deep_navy']};
  }}
  .tl-node-done {{ background: {COLORS['success']}; box-shadow: 0 0 10px rgba(31,174,122,0.55); }}
  .tl-node-next {{ background: {COLORS['primary_blue']}; box-shadow: 0 0 10px rgba(30,95,255,0.6); animation: pulse 1.8s ease-in-out infinite; }}
  .tl-node-pred {{ background: {COLORS['warning']}; box-shadow: 0 0 10px rgba(245,166,35,0.55); }}
  .tl-title {{ font-size: 13.5px; font-weight: 700; color: {COLORS['white']}; }}
  .tl-sub {{ font-size: 12px; color: {COLORS['muted']}; margin-top: 3px; line-height: 1.5; }}
  .tl-when {{ font-size: 11px; color: {COLORS['metallic_silver']}; font-family: 'JetBrains Mono', monospace; margin-top: 4px; }}
  /* ---------- AI decision panel ---------- */
  .insight-row {{
    display: flex; align-items: flex-start; gap: 13px; padding: 13px 14px;
    border-radius: 12px; border: 1px solid {COLORS['border']};
    background: rgba(255,255,255,0.03); margin-bottom: 10px;
    transition: border-color 0.2s ease;
  }}
  .insight-row:hover {{ border-color: rgba(30,95,255,0.4); }}
  .insight-icon {{
    width: 34px; height: 34px; border-radius: 10px; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center; font-size: 16px;
  }}
  .ins-warn {{ background: rgba(245,166,35,0.13); border: 1px solid rgba(245,166,35,0.3); }}
  .ins-crit {{ background: rgba(226,62,78,0.13); border: 1px solid rgba(226,62,78,0.3); }}
  .ins-ok   {{ background: rgba(31,174,122,0.13); border: 1px solid rgba(31,174,122,0.3); }}
  .ins-info {{ background: rgba(30,95,255,0.13); border: 1px solid rgba(30,95,255,0.3); }}
  .insight-title {{ font-size: 13px; font-weight: 700; color: {COLORS['white']}; }}
  .insight-sub {{ font-size: 12px; color: {COLORS['muted']}; margin-top: 2px; line-height: 1.5; }}
  /* ---------- Sidebar branding + nav (identical to homepage) ---------- */
  .nav-brand {{
    display: flex; align-items: center; gap: 14px;
    padding: 14px 6px 20px 6px; border-bottom: 1px solid {COLORS['border']}; margin-bottom: 16px;
  }}
  .nav-brand-logo img {{
    width: 52px; height: 52px; object-fit: contain; border-radius: 14px;
    background: rgba(30,95,255,0.10); border: 1px solid rgba(30,95,255,0.25);
    padding: 7px; box-shadow: 0 0 18px rgba(30,95,255,0.18);
  }}
  .nav-brand-name {{ font-size: 17px; font-weight: 800; letter-spacing: 1.6px; color: {COLORS['white']}; line-height: 1.1; margin: 0; }}
  .nav-brand-tag {{ font-size: 10.5px; color: {COLORS['muted']}; letter-spacing: 1.8px; text-transform: uppercase; margin-top: 4px; }}
  section[data-testid="stSidebar"] div[role="radiogroup"] {{ gap: 3px; }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label {{
    background: transparent; border-radius: 10px; padding: 9px 12px; margin: 0; width: 100%;
    border: 1px solid transparent; transition: background 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    cursor: pointer;
  }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {{ display: none; }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label p {{
    color: {COLORS['muted']}; font-size: 13.5px; font-weight: 500; transition: color 0.18s ease;
  }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{ background: rgba(255,255,255,0.05); }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label:hover p {{ color: {COLORS['metallic_silver']}; }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
    background: linear-gradient(90deg, rgba(30,95,255,0.28), rgba(30,95,255,0.12));
    border: 1px solid rgba(30,95,255,0.45);
    box-shadow: 0 0 16px rgba(30,95,255,0.25), inset 0 0 12px rgba(30,95,255,0.08);
  }}
  section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {{
    color: {COLORS['white']}; font-weight: 600;
  }}
  /* ---------- Sidebar system status ---------- */
  .status-panel {{
    background: rgba(255,255,255,0.03); border: 1px solid {COLORS['border']};
    border-radius: 14px; padding: 14px 16px; margin-top: 6px;
  }}
  .status-panel-title {{
    font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase;
    color: {COLORS['metallic_silver']}; margin-bottom: 12px; display: flex; align-items: center; gap: 7px;
  }}
  .status-row {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 12px; color: {COLORS['muted']}; padding: 5px 0;
    border-bottom: 1px solid rgba(185,194,208,0.06);
  }}
  .status-row:last-child {{ border-bottom: none; }}
  .status-ok {{
    color: {COLORS['success']}; font-weight: 600; display: inline-flex; align-items: center; gap: 6px; font-size: 11.5px;
  }}
  .status-ok::before {{
    content: ""; width: 7px; height: 7px; border-radius: 50%;
    background: {COLORS['success']}; box-shadow: 0 0 7px {COLORS['success']};
    animation: pulse 2.2s ease-in-out infinite;
  }}
  .status-value {{ color: {COLORS['white']}; font-weight: 600; font-size: 11.5px; font-family: 'JetBrains Mono', monospace; }}
  /* ---------- Bordered container -> glass ---------- */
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
  div[data-testid="stVerticalBlockBorderWrapper"] > div {{ padding: 6px 8px; }}
  hr {{ border-color: {COLORS['border']}; }}
  .footer-note {{
    text-align: center; color: {COLORS['muted']}; font-size: 11.5px; margin-top: 44px; letter-spacing: 0.4px;
  }}
</style>
""", unsafe_allow_html=True)

# ====================================================================================
# TELEMETRY SIMULATION  (deterministic base + gentle time-based live drift)
# ====================================================================================
N_POINTS = 180  # last 3 hours @ 1-min resolution
now = datetime.now()
timestamps = [now - timedelta(minutes=i) for i in range(N_POINTS - 1, -1, -1)]

# time-based phase makes readings drift slightly on every rerun -> "alive"
_phase = (time.time() % 3600) / 3600 * 2 * np.pi
rng = np.random.default_rng(104)


def _series(base, wave_amp, wave_freq, noise, clip_lo=None, clip_hi=None):
    t = np.linspace(0, 6 * np.pi, N_POINTS)
    s = base + wave_amp * np.sin(t * wave_freq + _phase) + np.cumsum(rng.normal(0, noise, N_POINTS)) * 0.15
    if clip_lo is not None:
        s = np.clip(s, clip_lo, clip_hi)
    return s


telemetry = {
    "Voltage":     {"data": _series(396, 6, 0.9, 0.35, 370, 410), "unit": "V",    "color": COLORS["primary_blue"], "rng_y": None},
    "Current":     {"data": _series(118, 34, 1.3, 0.9, 20, 210),  "unit": "A",    "color": COLORS["cyan"],         "rng_y": None},
    "Battery Temp":{"data": _series(39.2, 1.6, 0.6, 0.05, 33, 46),"unit": "°C",   "color": COLORS["warning"],      "rng_y": [30, 48]},
    "Motor Temp":  {"data": _series(41.8, 2.2, 0.8, 0.06, 34, 52),"unit": "°C",   "color": COLORS["critical"],     "rng_y": [30, 55]},
    "SOC":         {"data": np.clip(np.linspace(84, 68, N_POINTS) + rng.normal(0, 0.25, N_POINTS), 60, 90),
                    "unit": "%",    "color": COLORS["success"],      "rng_y": [55, 95]},
    "SOH":         {"data": np.clip(87.35 - np.linspace(0, 0.15, N_POINTS) + rng.normal(0, 0.02, N_POINTS), 86.9, 87.6),
                    "unit": "%",    "color": COLORS["violet"],       "rng_y": [86.5, 88]},
    "Speed":       {"data": np.clip(_series(42, 16, 1.8, 1.1), 0, 92), "unit": "km/h", "color": COLORS["metallic_silver"], "rng_y": [0, 100]},
}

# Live "current" values pulled from the tail of each stream
live = {k: float(v["data"][-1]) for k, v in telemetry.items()}

BATTERY_SOH = 87.2
BATTERY_SOC = round(live["SOC"], 0)
RUL_CYCLES = 642
BATT_TEMP = round(live["Battery Temp"], 1)
MOTOR_TEMP = round(live["Motor Temp"], 1)
SPEED = round(live["Speed"], 0)
HEALTH_SCORE = 91.4
EST_RANGE = 278

# ====================================================================================
# REUSABLE RENDER HELPERS
# ====================================================================================
def section(title: str):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def kpi_card(icon, label, value, unit, pct, bar_color):
    """Render one fixed-height KPI card with a mini progress bar."""
    st.markdown(
        f'<div class="glass-card kpi-card">'
        f'<div class="kpi-top"><div class="kpi-icon">{icon}</div>'
        f'<span class="kpi-spark"><span class="live-dot-blue"></span>LIVE</span></div>'
        f'<div class="kpi-value">{value}<span class="kpi-unit">{unit}</span></div>'
        f'<div class="kpi-label" title="{label}">{label}</div>'
        f'<div class="kpi-bar"><div class="kpi-bar-track">'
        f'<div class="kpi-bar-fill" style="width:{pct}%; background:{bar_color}; box-shadow:0 0 8px {bar_color};"></div>'
        f'</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def dark_fig(fig, height=250):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=8, b=8),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLORS["metallic_silver"], family="Inter", size=11),
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, color=COLORS["muted"]),
        yaxis=dict(showgrid=True, gridcolor="rgba(185,194,208,0.08)", zeroline=False, color=COLORS["muted"]),
        hoverlabel=dict(bgcolor=COLORS["navy_panel"], bordercolor=COLORS["primary_blue"],
                        font=dict(color=COLORS["white"], family="Inter", size=12)),
    )
    return fig


def hex_to_rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


def telemetry_chart(name: str, height=230):
    """One live telemetry stream: area line + glowing last-point marker."""
    meta = telemetry[name]
    y = meta["data"]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=timestamps, y=y, mode="lines",
        line=dict(color=meta["color"], width=2.2, shape="spline", smoothing=0.6),
        fill="tozeroy", fillcolor=hex_to_rgba(meta["color"], 0.10),
        name=name, hovertemplate="%{y:.1f} " + meta["unit"] + "<extra></extra>",
    ))
    # glowing "now" marker
    fig.add_trace(go.Scatter(
        x=[timestamps[-1]], y=[y[-1]], mode="markers",
        marker=dict(size=9, color=meta["color"], line=dict(color="white", width=1.5)),
        hovertemplate="NOW: %{y:.1f} " + meta["unit"] + "<extra></extra>",
    ))
    if meta["rng_y"]:
        fig.update_yaxes(range=meta["rng_y"])
    dark_fig(fig, height=height)
    return fig


def chart_block(name: str, subtitle: str, height=230):
    with st.container(border=True):
        st.markdown(
            f'<div style="display:flex; justify-content:space-between; align-items:baseline;">'
            f'<span class="chart-title">{name}</span>'
            f'<span style="font-size:12px; font-weight:700; color:{telemetry[name]["color"]}; '
            f'font-family:\'JetBrains Mono\', monospace;">'
            f'<span class="live-dot"></span>{live[name]:.1f} {telemetry[name]["unit"]}</span>'
            f'</div><div class="chart-subtitle">{subtitle}</div>',
            unsafe_allow_html=True,
        )
        st.plotly_chart(telemetry_chart(name, height), use_container_width=True,
                        config={"displayModeBar": False}, key=f"chart_{name}")


# ====================================================================================
# SIDEBAR — BRAND + NAVIGATION + SYSTEM STATUS  (identical styling to homepage)
# ====================================================================================
with st.sidebar:
    logo_html = (
        f'<img src="data:image/png;base64,{logo_b64}" alt="Primauros wing logo" />'
        if logo_b64 else
        '<div style="width:52px;height:52px;border-radius:14px;background:rgba(30,95,255,0.14);'
        'display:flex;align-items:center;justify-content:center;font-size:22px;">⚡</div>'
    )
    st.markdown(
        f'<div class="nav-brand">'
        f'<div class="nav-brand-logo">{logo_html}</div>'
        f'<div><div class="nav-brand-name">PRIMAUROS</div>'
        f'<div class="nav-brand-tag">Above and Beyond</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    nav_choice = st.radio(
        "Navigation",
        [
            "🏠  Fleet Command Center",
            "🚗  Vehicle Digital Twin",
            "🔋  Battery Intelligence",
            "🛠  Predictive Maintenance",
            "🤖  Fleet Decision AI",
            "🌱  Sustainability Analytics",
        ],
        index=1,  # Vehicle Digital Twin is ACTIVE on this page
        label_visibility="collapsed",
    )

    st.markdown("<hr>", unsafe_allow_html=True)

    st.markdown(
        f'<div class="status-panel">'
        f'<div class="status-panel-title">🖥 System Status</div>'
        f'<div class="status-row"><span>Backend</span><span class="status-ok">Operational</span></div>'
        f'<div class="status-row"><span>Database</span><span class="status-ok">Connected</span></div>'
        f'<div class="status-row"><span>API Gateway</span><span class="status-ok">Healthy</span></div>'
        f'<div class="status-row"><span>Digital Twin Engine</span><span class="status-ok">Live Sync</span></div>'
        f'<div class="status-row"><span>AI Inference Engine</span><span class="status-ok">Active</span></div>'
        f'<div class="status-row"><span>Last Sync</span><span class="status-value">{datetime.now().strftime("%H:%M:%S")}</span></div>'
        f'<div class="status-row"><span>Latency</span><span class="status-value">42 ms</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

# ====================================================================================
# TOP HERO — VEHICLE EV-104 DIGITAL TWIN
# ====================================================================================
suv_html = (
    f'<img src="data:image/png;base64,{suv_b64}" alt="EV-104 — Modern Electric SUV" />'
    if suv_b64 else
    f'<div style="color:{COLORS["muted"]}; font-size:13px; text-align:center; padding:40px;">'
    f'🚙<br><br>Vehicle render placeholder<br>'
    f'<span style="font-size:11px;">Place image at assets/images/ev_suv.png</span></div>'
)

st.markdown(
    f'<div class="twin-hero">'
    f'<div class="twin-hero-grid">'
    f'<div>'
    f'<div class="twin-breadcrumb">Fleet Command Center &nbsp;›&nbsp; North Plant Cluster 4 &nbsp;›&nbsp; <b>Vehicle {VEHICLE_ID}</b></div>'
    f'<div class="twin-title-row">'
    f'<span class="twin-title">Vehicle {VEHICLE_ID}</span>'
    f'<span class="status-chip chip-online"><span class="live-dot"></span>Online</span>'
    f'<span class="status-chip chip-active">Digital Twin · Active</span>'
    f'<span class="status-chip chip-live"><span class="live-dot-blue"></span>Sync · Live</span>'
    f'</div>'
    f'<div class="twin-model">Industrial Electric SUV · Platform AV-9X · VIN PRM104AV9X2088 · Commissioned Mar 2024</div>'
    f'<div class="twin-meta">'
    f'<div class="twin-meta-item">Last Sync<b>2 seconds ago</b></div>'
    f'<div class="twin-meta-item">Location<b>North Plant Cluster 4</b></div>'
    f'<div class="twin-meta-item">Twin ID<b>{TWIN_ID}</b></div>'
    f'<div class="twin-meta-item">Operator Shift<b>A — Day (06:00–14:00)</b></div>'
    f'<div class="twin-meta-item">Firmware<b>v4.7.2 (latest)</b></div>'
    f'<div class="twin-meta-item">Session<b>{datetime.now().strftime("%d %b %Y, %H:%M")}</b></div>'
    f'</div>'
    f'</div>'
    f'<div class="twin-vehicle-wrap"><div class="twin-scanline"></div>{suv_html}</div>'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# ====================================================================================
# SECTION 1 — VEHICLE OVERVIEW CARDS
# ====================================================================================
section("Vehicle Overview · Real-Time State")

overview = [
    ("🔋", "Battery SOH",          f"{BATTERY_SOH}", "%",      BATTERY_SOH,        COLORS["violet"]),
    ("⚡", "Battery SOC",          f"{BATTERY_SOC:.0f}", "%",  BATTERY_SOC,        COLORS["success"]),
    ("♻️", "Remaining Useful Life", f"{RUL_CYCLES}", "cycles", RUL_CYCLES / 10,    COLORS["primary_blue"]),
    ("🌡", "Battery Temperature",   f"{BATT_TEMP}", "°C",      BATT_TEMP / 60*100, COLORS["warning"]),
    ("🔥", "Motor Temperature",     f"{MOTOR_TEMP}", "°C",     MOTOR_TEMP / 60*100,COLORS["critical"]),
    ("🚀", "Vehicle Speed",         f"{SPEED:.0f}", "km/h",    SPEED,              COLORS["cyan"]),
    ("🩺", "Health Score",          f"{HEALTH_SCORE}", "%",    HEALTH_SCORE,       COLORS["success"]),
    ("🧭", "Estimated Range",       f"{EST_RANGE}", "km",      EST_RANGE / 4,      COLORS["primary_blue"]),
]

row1 = st.columns(4, gap="medium")
row2 = st.columns(4, gap="medium")
for col, (icon, label, value, unit, pct, color) in zip(row1 + row2, overview):
    with col:
        kpi_card(icon, label, value, unit, min(max(pct, 4), 100), color)

# ====================================================================================
# SECTION 2 — LIVE TELEMETRY
# ====================================================================================
section("Live Telemetry · Streaming @ 1 Hz")

t_row1 = st.columns(2, gap="medium")
with t_row1[0]:
    chart_block("Voltage", "Pack terminal voltage — last 3 hours", height=240)
with t_row1[1]:
    chart_block("Current", "Discharge / regen current draw", height=240)

t_row2 = st.columns(2, gap="medium")
with t_row2[0]:
    chart_block("Battery Temp", "Pack thermal profile — cell average", height=225)
with t_row2[1]:
    chart_block("Motor Temp", "Stator winding temperature", height=225)

t_row3 = st.columns(3, gap="medium")
with t_row3[0]:
    chart_block("SOC", "State of Charge — discharge session", height=205)
with t_row3[1]:
    chart_block("SOH", "State of Health — degradation micro-trend", height=205)
with t_row3[2]:
    chart_block("Speed", "Vehicle speed — duty cycle", height=205)

# ====================================================================================
# SECTION 3 — DIGITAL TWIN STATUS
# ====================================================================================
section("Digital Twin Status")

st.markdown(
    f'<div class="glass-card">'
    f'<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:18px;">'
    f'<div style="display:flex; align-items:center; gap:12px;">'
    f'<span style="font-size:15px; font-weight:700; color:{COLORS["white"]};">🛰 Twin Runtime — {TWIN_ID}</span>'
    f'<span class="status-chip chip-online"><span class="live-dot"></span>Online</span>'
    f'</div>'
    f'<span style="font-size:11.5px; color:{COLORS["muted"]}; font-family:\'JetBrains Mono\', monospace;">'
    f'Physics model v3.2 · Kalman-fused state estimation</span>'
    f'</div>'
    f'<div class="twin-status-grid">'
    f'<div class="tw-stat"><div class="tw-stat-label">Synchronization</div>'
    f'<div class="tw-stat-value tw-ok">98.7%</div></div>'
    f'<div class="tw-stat"><div class="tw-stat-label">AI Engine</div>'
    f'<div class="tw-stat-value"><span class="live-dot"></span><span class="tw-ok">Connected</span></div></div>'
    f'<div class="tw-stat"><div class="tw-stat-label">Cloud</div>'
    f'<div class="tw-stat-value"><span class="live-dot"></span><span class="tw-ok">Connected</span></div></div>'
    f'<div class="tw-stat"><div class="tw-stat-label">Sensor Network</div>'
    f'<div class="tw-stat-value"><span class="live-dot"></span><span class="tw-ok">Healthy</span></div></div>'
    f'<div class="tw-stat"><div class="tw-stat-label">Latency</div>'
    f'<div class="tw-stat-value">42 ms</div></div>'
    f'<div class="tw-stat"><div class="tw-stat-label">Update Frequency</div>'
    f'<div class="tw-stat-value">1 sec</div></div>'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# ====================================================================================
# SECTION 4 — AI PREDICTION
# ====================================================================================
section("AI Prediction · Predictive Maintenance Engine")

ai_left, ai_right = st.columns([1.6, 1], gap="medium")

with ai_left:
    st.markdown(
        f'<div class="ai-card">'
        f'<div class="ai-top-row">'
        f'<div class="ai-tag">🤖 AI Predictive Insight</div>'
        f'<div class="risk-badge">⚠ Risk Level · Medium</div>'
        f'</div>'
        f'<div class="ai-headline">Vehicle {VEHICLE_ID} shows early signs of battery degradation.</div>'
        f'<div class="ai-detail">'
        f'Digital twin simulation combined with electrochemical degradation modeling indicates accelerated '
        f'cell imbalance (ΔV 46 mV across modules 3–5) and thermal drift on Battery Pack B. Projected SOH '
        f'crosses the 85% service threshold within the prediction horizon.'
        f'</div>'
        f'<div class="ai-action-callout">'
        f'<b>⚠ RECOMMENDED ACTION</b> &nbsp;—&nbsp; Schedule battery maintenance within '
        f'<b>12 days</b>. Book a diagnostic bay at North Depot 2 to prevent unplanned downtime.'
        f'</div>'
        f'<div class="ai-impact-grid">'
        f'<div class="ai-impact"><div class="ai-impact-label">Confidence</div>'
        f'<div class="ai-impact-value" style="color:{COLORS["success"]};">92.4%</div></div>'
        f'<div class="ai-impact"><div class="ai-impact-label">Downtime Saved</div>'
        f'<div class="ai-impact-value">11 hrs</div></div>'
        f'<div class="ai-impact"><div class="ai-impact-label">Cost Saved</div>'
        f'<div class="ai-impact-value">₹42,000</div></div>'
        f'<div class="ai-impact"><div class="ai-impact-label">Service Window</div>'
        f'<div class="ai-impact-value" style="color:{COLORS["warning"]};">12 days</div></div>'
        f'</div>'
        f'<div class="ai-meta">Source: Predictive Maintenance Engine v3.2 &nbsp;|&nbsp; '
        f'Twin: {TWIN_ID} &nbsp;|&nbsp; Model: Degradation-LSTM Ensemble &nbsp;|&nbsp; '
        f'Inference: {datetime.now().strftime("%H:%M:%S")}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

with ai_right:
    with st.container(border=True):
        st.markdown(
            f'<div class="chart-title">Model Confidence</div>'
            f'<div class="chart-subtitle">Degradation-LSTM ensemble agreement</div>',
            unsafe_allow_html=True,
        )
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=92.4,
            number={"suffix": "%", "font": {"size": 40, "color": COLORS["white"], "family": "Inter"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": COLORS["muted"],
                         "tickfont": {"size": 10, "color": COLORS["muted"]}},
                "bar": {"color": COLORS["primary_blue"], "thickness": 0.28},
                "bgcolor": "rgba(255,255,255,0.04)",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 60], "color": "rgba(226,62,78,0.15)"},
                    {"range": [60, 85], "color": "rgba(245,166,35,0.15)"},
                    {"range": [85, 100], "color": "rgba(31,174,122,0.18)"},
                ],
                "threshold": {"line": {"color": COLORS["success"], "width": 3},
                              "thickness": 0.8, "value": 92.4},
            },
        ))
        fig_gauge.update_layout(
            height=252, margin=dict(l=28, r=28, t=26, b=8),
            paper_bgcolor="rgba(0,0,0,0)", font=dict(color=COLORS["metallic_silver"], family="Inter"),
        )
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})
        st.markdown(
            f'<div style="text-align:center; font-size:11.5px; color:{COLORS["muted"]}; padding-bottom:8px;">'
            f'<span class="pill pill-ok">HIGH CONFIDENCE</span>&nbsp;&nbsp;'
            f'Validated on 14,200 fleet-hours</div>',
            unsafe_allow_html=True,
        )

# ====================================================================================
# SECTION 5 — DIGITAL TWIN VISUALIZATION
# ====================================================================================
section("Digital Twin Visualization")

twin_viz_html = (
    f'<img src="data:image/png;base64,{twin_b64}" alt="Digital twin visualization" '
    f'style="width:100%; height:auto; max-height:460px; object-fit:contain; border-radius:16px; '
    f'position:relative; z-index:1; filter:drop-shadow(0 14px 34px rgba(30,95,255,0.3));" />'
    if twin_b64 else
    f'<div style="color:{COLORS["muted"]}; font-size:13px; text-align:center; padding:70px 20px;">'
    f'🛰<br><br>Digital twin illustration placeholder<br>'
    f'<span style="font-size:11px;">Place image at assets/images/illustration.png</span></div>'
)

st.markdown(
    f'<div class="glass-card" style="padding:26px;">'
    f'<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:16px;">'
    f'<div>'
    f'<div style="font-size:15px; font-weight:700; color:{COLORS["white"]};">Physical Asset ⇄ Virtual Twin</div>'
    f'<div style="font-size:11.5px; color:{COLORS["muted"]}; margin-top:3px;">'
    f'Bidirectional state mirroring · 214 telemetry channels · 1 Hz refresh</div>'
    f'</div>'
    f'<span class="status-chip chip-live"><span class="live-dot-blue"></span>Mirroring Live</span>'
    f'</div>'
    f'<div style="position:relative; border-radius:18px; padding:14px; background:rgba(255,255,255,0.04); '
    f'border:1px solid rgba(255,255,255,0.10); overflow:hidden;">'
    f'<div class="twin-scanline"></div>'
    f'{twin_viz_html}'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# ====================================================================================
# SECTION 6 — SENSOR HEALTH
# ====================================================================================
section("Sensor Network Health")

sensors = [
    ("🔋", "Battery Sensor",   "ok",   f"{live['Voltage']:.1f} V · {BATT_TEMP} °C", 97),
    ("⚙️", "Motor Sensor",     "ok",   f"{MOTOR_TEMP} °C · 3,180 rpm",              95),
    ("🌡", "Temperature Array", "ok",   f"{BATT_TEMP} °C avg · 24 probes",           98),
    ("📡", "GPS Module",        "ok",   "30.901° N · 75.857° E · 9 sats",            99),
    ("🔌", "Current Sensor",    "warn", f"{live['Current']:.0f} A · drift +0.8%",    84),
    ("⚡", "Voltage Sensor",    "ok",   f"{live['Voltage']:.1f} V",                  96),
    ("📈", "Accelerometer",     "ok",   "0.42 g peak · 3-axis nominal",              97),
    ("🧭", "Gyroscope",         "ok",   "0.9 °/s drift · calibrated",                94),
]

PILL = {"ok": ("pill-ok", "Healthy"), "warn": ("pill-warn", "Degraded"), "crit": ("pill-crit", "Fault")}


def health_color(h):
    if h >= 92:
        return COLORS["success"]
    if h >= 80:
        return COLORS["warning"]
    return COLORS["critical"]


sensor_rows = "".join(
    f'<div class="sensor-row">'
    f'<span class="sensor-name">{icon} {name}</span>'
    f'<span><span class="pill {PILL[status][0]}">{PILL[status][1]}</span></span>'
    f'<span class="sensor-reading">{reading}</span>'
    f'<span class="sensor-col-health">'
    f'<div class="health-track"><div class="health-fill" style="width:{health}%; '
    f'background:{health_color(health)}; box-shadow:0 0 8px {health_color(health)};"></div></div>'
    f'<div class="health-num">{health}%</div>'
    f'</span>'
    f'</div>'
    for icon, name, status, reading, health in sensors
)

st.markdown(
    f'<div class="glass-card" style="padding:18px 16px;">'
    f'<div class="sensor-header"><span>Sensor</span><span>Status</span><span>Last Reading</span>'
    f'<span class="sensor-col-health">Health</span></div>'
    f'{sensor_rows}'
    f'</div>',
    unsafe_allow_html=True,
)

# ====================================================================================
# SECTION 7 — MAINTENANCE TIMELINE
# ====================================================================================
section("Maintenance Timeline")

tl_left, tl_right = st.columns([1.35, 1], gap="medium")

timeline_items = [
    ("done", "Battery Inspection", "Full pack diagnostic · 96 cells verified · no anomalies", "Completed · 14 May 2026"),
    ("done", "Software Update", "Firmware v4.7.2 · BMS thermal calibration patch applied OTA", "Completed · 02 Jun 2026"),
    ("next", "Cooling System Check", "Coolant flow validation + pump duty test at North Depot 2", "Upcoming · 15 Jul 2026"),
    ("next", "Motor Inspection", "Stator winding insulation test · bearing vibration analysis", "Scheduled · 28 Jul 2026"),
    ("pred", "Predicted Battery Service", "AI-predicted intervention — cell balancing on Pack B, modules 3–5", "⚠ 12 days remaining · AI Confidence 92.4%"),
]

NODE = {"done": "tl-node-done", "next": "tl-node-next", "pred": "tl-node-pred"}

timeline_html = "".join(
    f'<div class="tl-item">'
    f'<div class="tl-node {NODE[kind]}"></div>'
    f'<div class="tl-title">{title}</div>'
    f'<div class="tl-sub">{sub}</div>'
    f'<div class="tl-when">{when}</div>'
    f'</div>'
    for kind, title, sub, when in timeline_items
)

with tl_left:
    st.markdown(
        f'<div class="glass-card" style="height:100%;">'
        f'<div style="font-size:14.5px; font-weight:700; color:{COLORS["white"]}; margin-bottom:18px;">'
        f'🛠 Service History &amp; Forecast</div>'
        f'<div class="timeline">{timeline_html}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

# ====================================================================================
# SECTION 8 — AI DECISION PANEL
# ====================================================================================
insights = [
    ("ins-warn", "🔋", "Battery health declining",
     "SOH trend −0.4% over 7 days. Cell group 3–5 imbalance widening; balancing cycle recommended."),
    ("ins-crit", "⚡", "Charging behaviour abnormal",
     "3 fast-charge sessions exceeded 0.9C this week. Thermal stress accelerating calendar ageing."),
    ("ins-ok", "❄️", "Cooling system operating normally",
     "Coolant ΔT stable at 4.2 °C under load. Pump duty within nominal envelope."),
    ("ins-info", "📈", "Predicted efficiency next week: 89.7%",
     "Twin simulation of scheduled duty cycles projects a 0.6% efficiency gain after cell balancing."),
]

insight_html = "".join(
    f'<div class="insight-row">'
    f'<div class="insight-icon {cls}">{icon}</div>'
    f'<div><div class="insight-title">{title}</div>'
    f'<div class="insight-sub">{sub}</div></div>'
    f'</div>'
    for cls, icon, title, sub in insights
)

with tl_right:
    st.markdown(
        f'<div class="glass-card" style="height:100%;">'
        f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">'
        f'<span style="font-size:14.5px; font-weight:700; color:{COLORS["white"]};">🤖 AI Decision Panel</span>'
        f'<span class="status-chip chip-active" style="font-size:10px; padding:4px 10px;">Auto-Generated</span>'
        f'</div>'
        f'{insight_html}'
        f'<div style="font-size:11px; color:{COLORS["muted"]}; margin-top:12px;">'
        f'Insights refreshed every inference cycle · Fleet Decision AI v2.8</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

# ====================================================================================
# FOOTER
# ====================================================================================
st.markdown(
    f'<div class="footer-note">'
    f'AnantVahana™ Vehicle Digital Twin &nbsp;·&nbsp; {VEHICLE_ID} / {TWIN_ID} &nbsp;·&nbsp; '
    f'Primauros Technologies &nbsp;·&nbsp; "Above and Beyond" &nbsp;·&nbsp; '
    f'All data shown is simulated for demonstration purposes.'
    f'</div>',
    unsafe_allow_html=True,
)
