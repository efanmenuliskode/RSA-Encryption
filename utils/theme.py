from __future__ import annotations

import html
from typing import Any

import streamlit as st

GOOGLE_FONTS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Noto+Sans:ital,wght@0,400..800;1,400..800&"
    "family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap"
)


def apply_modern_blue_theme(dark_mode: bool = False) -> None:
    """Menerapkan tema UI/UX Neo-Brutalism (JEDI Dashboard) untuk Light Mode & Dark Mode."""
    if dark_mode:
        palette = {
            "app_bg": "#1D2228",
            "header_bg": "rgba(29, 34, 40, 0.94)",
            "sidebar_bg": "#3F5C4E",
            "surface": "#2B313A",
            "surface_alt": "#232830",
            "yellow_card": "#E09F1F",
            "yellow_inner": "#D69516",
            "yellow_border": "#141414",
            "yellow_text": "#141414",
            "yellow_sub": "#261E0A",
            "yellow_tag_bg": "#141414",
            "yellow_tag_text": "#FFFFFF",
            "lavender_card": "#C155C2",
            "lavender_text": "#141414",
            "mint_card": "#3F5C4E",
            "mint_text": "#FFFFFF",
            "input_bg": "#262C34",
            "input_step_bg": "#323943",
            "code_bg": "#1F242B",
            "inline_code_bg": "#E09F1F",
            "inline_code_text": "#141414",
            "inline_code_border": "#141414",
            "text_primary": "#FFFFFF",
            "text_secondary": "#C9D1D9",
            "text_muted": "#8B949E",
            "border": "#111317",
            "outline_box_border": "#FFFFFF",
            "outline_box_bg": "transparent",
            "shadow_color": "#0B0D10",
            "btn_bg": "#121417",
            "btn_text": "#FFFFFF",
            "nav_active_bg": "#121417",
            "nav_active_text": "#FFFFFF",
            "nav_hover": "rgba(18, 20, 23, 0.28)",
            "nav_text": "#F3F4F6",
            "alert_info_bg": "#C155C2",
            "alert_info_border": "#111317",
            "alert_info_text": "#141414",
            "alert_success_bg": "#3F5C4E",
            "alert_success_border": "#111317",
            "alert_success_text": "#FFFFFF",
            "alert_warn_bg": "#E09F1F",
            "alert_warn_border": "#111317",
            "alert_warn_text": "#141414",
            "alert_err_bg": "#B91C1C",
            "alert_err_border": "#111317",
            "alert_err_text": "#FFFFFF",
            "table_head_bg": "#E09F1F",
            "table_head_text": "#141414",
            "table_row_even": "#252B33",
            "table_row_odd": "#2B313A",
            "table_row_hover": "#363E4A",
        }
    else:
        palette = {
            "app_bg": "#FAF4E8",
            "header_bg": "rgba(250, 244, 232, 0.94)",
            "sidebar_bg": "#B2D8B8",
            "surface": "#FFFFFF",
            "surface_alt": "#F5EFE2",
            "yellow_card": "#F6C844",
            "yellow_inner": "#F8D362",
            "yellow_border": "#141414",
            "yellow_text": "#141414",
            "yellow_sub": "#2E2A1F",
            "yellow_tag_bg": "#FFFFFF",
            "yellow_tag_text": "#141414",
            "lavender_card": "#F3C4FB",
            "lavender_text": "#141414",
            "mint_card": "#B2D8B8",
            "mint_text": "#141414",
            "input_bg": "#FFFFFF",
            "input_step_bg": "#F5EFE2",
            "code_bg": "#F5EFE2",
            "inline_code_bg": "#F6C844",
            "inline_code_text": "#141414",
            "inline_code_border": "#141414",
            "text_primary": "#141414",
            "text_secondary": "#38352E",
            "text_muted": "#6E685C",
            "border": "#141414",
            "outline_box_border": "#141414",
            "outline_box_bg": "#FFFFFF",
            "shadow_color": "#141414",
            "btn_bg": "#141414",
            "btn_text": "#FFFFFF",
            "nav_active_bg": "#141414",
            "nav_active_text": "#FFFFFF",
            "nav_hover": "rgba(20, 20, 20, 0.10)",
            "nav_text": "#141414",
            "alert_info_bg": "#F3C4FB",
            "alert_info_border": "#141414",
            "alert_info_text": "#141414",
            "alert_success_bg": "#B2D8B8",
            "alert_success_border": "#141414",
            "alert_success_text": "#141414",
            "alert_warn_bg": "#F6C844",
            "alert_warn_border": "#141414",
            "alert_warn_text": "#141414",
            "alert_err_bg": "#FFB4B4",
            "alert_err_border": "#141414",
            "alert_err_text": "#141414",
            "table_head_bg": "#F6C844",
            "table_head_text": "#141414",
            "table_row_even": "#FAF4E8",
            "table_row_odd": "#FFFFFF",
            "table_row_hover": "#F3C4FB",
        }

    st.markdown(
        f"""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="{GOOGLE_FONTS_URL}" rel="stylesheet">
        <style>
            @import url('{GOOGLE_FONTS_URL}');

            :root {{
                --nb-surface: {palette["surface"]};
                --nb-border: {palette["border"]};
                --nb-shadow: {palette["shadow_color"]};
                --nb-text: {palette["text_primary"]};
                --nb-sub: {palette["text_secondary"]};
            }}

            /* Header bar bawaan Streamlit */
            [data-testid="stHeader"] {{
                background: {palette["header_bg"]} !important;
                border-bottom: 2px solid {palette["border"]};
            }}
            [data-testid="stHeader"] button,
            [data-testid="stHeader"] svg {{
                color: {palette["text_primary"]} !important;
            }}

            /* Latar utama aplikasi */
            .stApp {{
                background: {palette["app_bg"]} !important;
                color: {palette["text_primary"]};
                font-family: 'Noto Sans', sans-serif;
            }}

            /* Tipografi: Heading memakai Space Mono (gaya JEDI), Body memakai Noto Sans */
            .stApp h1, .stApp h2, .stApp h3, .stApp h4,
            .nb-mono,
            .stApp [data-testid="stMetricValue"] {{
                font-family: 'Space Mono', monospace !important;
                color: {palette["text_primary"]} !important;
                letter-spacing: -0.02em;
            }}

            .stApp p, .stApp label, .stApp li,
            .stApp input, .stApp textarea, .stApp select,
            .stApp button,
            .stApp [data-testid="stMarkdownContainer"],
            .stApp [data-testid="stMetricLabel"],
            .stApp [data-testid="stCaptionContainer"],
            [data-testid="stSidebar"] [data-testid="stSidebarNavLink"] span,
            [data-testid="stSidebar"] .stMarkdown {{
                font-family: 'Noto Sans', sans-serif !important;
            }}

            .stApp p, .stApp li, .stApp label,
            .stApp [data-testid="stMarkdownContainer"] {{
                color: {palette["text_primary"]};
            }}
            .stApp [data-testid="stCaptionContainer"] p {{
                color: {palette["text_secondary"]} !important;
            }}
            .stApp [data-testid="stTooltipIcon"] svg,
            .stApp [data-testid="stWidgetLabel"] svg {{
                color: {palette["text_secondary"]} !important;
            }}

            /* Switch tema simpel di kanan atas */
            [data-testid="stToggle"] {{
                background: {palette["surface"]};
                border: 2px solid {palette["outline_box_border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                padding: 0.2rem 0.55rem;
                border-radius: 0px !important;
                display: inline-flex;
                align-items: center;
            }}
            [data-testid="stToggle"] label p {{
                font-size: 1.15rem !important;
                line-height: 1 !important;
            }}

            /* Sidebar Sage Green (gaya JEDI Light & Dark) */
            [data-testid="stSidebar"] {{
                background: {palette["sidebar_bg"]} !important;
                border-right: 2px solid {palette["border"]} !important;
            }}
            [data-testid="stSidebar"] p,
            [data-testid="stSidebar"] li,
            [data-testid="stSidebar"] h1,
            [data-testid="stSidebar"] h2,
            [data-testid="stSidebar"] h3 {{
                color: {palette["nav_text"]} !important;
            }}
            [data-testid="stSidebarNavLink"] {{
                border-radius: 0px !important;
                margin: 0.25rem 0.5rem;
                padding: 0.5rem 0.75rem !important;
                border: 2px solid transparent;
                transition: all 0.12s ease;
            }}
            [data-testid="stSidebarNavLink"],
            [data-testid="stSidebarNavLink"] span,
            [data-testid="stSidebarNavLink"] p,
            [data-testid="stSidebarNavLink"] div {{
                color: {palette["nav_text"]} !important;
                font-weight: 600 !important;
            }}
            [data-testid="stSidebarNavLink"]:hover {{
                background-color: {palette["nav_hover"]} !important;
                border: 2px solid {palette["border"]};
            }}
            [data-testid="stSidebarNavLink"][aria-current="page"] {{
                background: {palette["nav_active_bg"]} !important;
                border: 2px solid {palette["border"]} !important;
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
            }}
            [data-testid="stSidebarNavLink"][aria-current="page"],
            [data-testid="stSidebarNavLink"][aria-current="page"] span,
            [data-testid="stSidebarNavLink"][aria-current="page"] p,
            [data-testid="stSidebarNavLink"][aria-current="page"] div {{
                color: {palette["nav_active_text"]} !important;
                font-weight: 700 !important;
            }}

            /* Brand logo JEDI-style di sidebar */
            .nb-brand {{
                display: flex;
                align-items: center;
                gap: 0.65rem;
                margin: 0 0 1rem 0;
                padding-bottom: 0.85rem;
                border-bottom: 2px solid {palette["border"]};
            }}
            .nb-brand-icon {{
                background: {palette["outline_box_bg"]};
                color: {palette["nav_text"]};
                border: 2px solid {palette["outline_box_border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                padding: 0.25rem 0.5rem;
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                font-size: 0.95rem;
            }}
            .nb-brand-text {{
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                font-size: 1.35rem;
                letter-spacing: 0.04em;
                color: {palette["nav_text"]};
            }}

            /* Header Halaman (gaya "Trainer info") */
            .nb-page-header {{
                display: flex;
                align-items: center;
                gap: 0.9rem;
                margin-bottom: 1.1rem;
            }}
            .nb-back-box {{
                background: {palette["outline_box_bg"]};
                color: {palette["text_primary"]};
                border: 2px solid {palette["outline_box_border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                width: 42px;
                height: 42px;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                font-size: 0.95rem;
                flex-shrink: 0;
            }}
            .nb-page-title {{
                font-family: 'Space Mono', monospace;
                font-size: 2.15rem;
                font-weight: 700;
                color: {palette["text_primary"]};
                margin: 0;
                line-height: 1.15;
            }}
            .nb-page-sub {{
                font-size: 0.95rem;
                color: {palette["text_secondary"]};
                margin: 0.15rem 0 0 0;
            }}

            /* Kartu Utama Kuning Mustard / Amber (gaya kartu "Hillary Bale") */
            .nb-yellow-card {{
                background: {palette["yellow_card"]};
                color: {palette["yellow_text"]};
                border: 2px solid {palette["yellow_border"]};
                box-shadow: 6px 6px 0px {palette["shadow_color"]};
                padding: 1.35rem 1.5rem;
                margin: 0.5rem 0 1.25rem 0;
            }}
            .nb-yellow-header {{
                display: flex;
                justify-content: space-between;
                align-items: flex-start;
                flex-wrap: wrap;
                gap: 0.5rem;
                margin-bottom: 0.9rem;
            }}
            .nb-yellow-title {{
                font-family: 'Space Mono', monospace !important;
                font-size: 1.45rem !important;
                font-weight: 700 !important;
                color: {palette["yellow_text"]} !important;
                margin: 0 !important;
            }}
            .nb-yellow-sub {{
                font-size: 0.9rem !important;
                color: {palette["yellow_sub"]} !important;
                margin: 0.15rem 0 0 0 !important;
                font-weight: 600 !important;
            }}
            .nb-tag-row {{
                display: flex;
                gap: 0.45rem;
            }}
            .nb-tag-box {{
                background: {palette["yellow_tag_bg"]};
                color: {palette["yellow_tag_text"]};
                border: 2px solid {palette["yellow_border"]};
                padding: 0.22rem 0.6rem;
                font-family: 'Space Mono', monospace;
                font-size: 0.78rem;
                font-weight: 700;
            }}
            .nb-stats-grid {{
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: 0.75rem;
            }}
            @media (max-width: 768px) {{
                .nb-stats-grid {{
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }}
            }}
            .nb-stat-box {{
                background: {palette["yellow_inner"]};
                border: 2px solid {palette["yellow_border"]};
                padding: 0.7rem 0.85rem;
            }}
            .nb-stat-val {{
                font-family: 'Space Mono', monospace;
                font-size: 1.35rem;
                font-weight: 700;
                color: {palette["yellow_text"]};
                word-break: break-all;
            }}
            .nb-stat-lbl {{
                font-size: 0.8rem;
                color: {palette["yellow_sub"]};
                margin-top: 0.15rem;
                font-weight: 700;
            }}

            /* Kartu Lavender / Orchid Purple (gaya kartu rating 4.4 / 5.0) */
            .nb-lavender-badge {{
                display: inline-block;
                background: {palette["lavender_card"]};
                color: {palette["lavender_text"]};
                border: 2px solid {palette["border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                padding: 0.25rem 0.7rem;
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                font-size: 0.85rem;
                margin-bottom: 0.5rem;
            }}
            .nb-mint-badge {{
                display: inline-block;
                background: {palette["mint_card"]};
                color: {palette["mint_text"]};
                border: 2px solid {palette["border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                padding: 0.25rem 0.7rem;
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                font-size: 0.85rem;
                margin-bottom: 0.5rem;
            }}

            /* Heading bagian (gaya "Work experience" / "Students reviews") */
            .rsa-section-title {{
                font-family: 'Space Mono', monospace;
                color: {palette["text_primary"]};
                font-size: 1.35rem;
                font-weight: 700;
                margin: 0.65rem 0 0.85rem 0;
                padding: 0.3rem 0.75rem;
                background: {palette["surface"]};
                border: 2px solid {palette["border"]};
                box-shadow: 4px 4px 0px {palette["shadow_color"]};
                display: inline-block;
            }}

            /* Divider */
            .stApp hr {{
                border-top: 2px solid {palette["border"]} !important;
                opacity: 1 !important;
            }}

            /* Kartu Container berbingkai (st.container(border=True)) */
            [data-testid="stVerticalBlockBorderWrapper"] {{
                background: {palette["surface"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                box-shadow: 5px 5px 0px {palette["shadow_color"]} !important;
            }}

            /* Kartu Metric */
            [data-testid="stMetric"] {{
                background: {palette["surface"]};
                border: 2px solid {palette["border"]};
                border-radius: 0px !important;
                padding: 0.85rem 1rem;
                box-shadow: 4px 4px 0px {palette["shadow_color"]};
            }}

            /* Inline code */
            .stApp :not(pre) > code {{
                font-family: 'Space Mono', monospace !important;
                background-color: {palette["inline_code_bg"]} !important;
                color: {palette["inline_code_text"]} !important;
                border: 1.5px solid {palette["inline_code_border"]} !important;
                border-radius: 0px !important;
                padding: 0.08rem 0.4rem !important;
                font-weight: 700;
            }}

            /* Blok kode st.code() */
            .stApp pre,
            .stApp [data-testid="stCode"] pre,
            .stApp [data-testid="stCode"] code {{
                font-family: 'Space Mono', monospace !important;
                background-color: transparent !important;
                color: {palette["text_primary"]} !important;
                border: none !important;
            }}
            [data-testid="stCode"] {{
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                background-color: {palette["code_bg"]} !important;
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
            }}
            [data-testid="stCode"] button {{
                color: {palette["text_primary"]} !important;
            }}

            /* Input teks & angka */
            .stNumberInput input, .stTextArea textarea, .stTextInput input {{
                background-color: {palette["input_bg"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                color: {palette["text_primary"]} !important;
                font-weight: 600 !important;
            }}
            .stNumberInput input::placeholder,
            .stTextArea textarea::placeholder,
            .stTextInput input::placeholder {{
                color: {palette["text_muted"]} !important;
                opacity: 0.85 !important;
            }}
            [data-testid="stNumberInputContainer"] {{
                background-color: {palette["input_bg"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
            }}
            .stTextArea > div, .stTextInput > div > div {{
                border-radius: 0px !important;
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
            }}
            [data-testid="stNumberInputStepDown"],
            [data-testid="stNumberInputStepUp"] {{
                background-color: {palette["input_step_bg"]} !important;
                color: {palette["text_primary"]} !important;
                border-left: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
            }}

            /* Tombol utama Neo-Brutalist (gaya "Request session" hitam tegas) */
            .stButton > button[kind="primary"] {{
                background: {palette["btn_bg"]} !important;
                color: {palette["btn_text"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                padding: 0.58rem 1.45rem !important;
                font-family: 'Space Mono', monospace !important;
                font-size: 0.96rem !important;
                font-weight: 700 !important;
                box-shadow: 4px 4px 0px {palette["shadow_color"]} !important;
                transition: transform 0.1s ease, box-shadow 0.1s ease !important;
            }}
            .stButton > button[kind="primary"] p {{
                color: {palette["btn_text"]} !important;
                font-family: 'Space Mono', monospace !important;
                font-weight: 700 !important;
            }}
            .stButton > button[kind="primary"]:hover {{
                transform: translate(-1px, -1px);
                box-shadow: 5px 5px 0px {palette["shadow_color"]} !important;
            }}
            .stButton > button[kind="primary"]:active {{
                transform: translate(2px, 2px);
                box-shadow: 2px 2px 0px {palette["shadow_color"]} !important;
            }}
            .stButton > button[kind="secondary"] {{
                background: {palette["surface"]} !important;
                color: {palette["text_primary"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                padding: 0.5rem 1.15rem !important;
                font-family: 'Space Mono', monospace !important;
                font-size: 0.88rem !important;
                font-weight: 700 !important;
                box-shadow: 3px 3px 0px {palette["shadow_color"]} !important;
                transition: transform 0.1s ease, box-shadow 0.1s ease !important;
            }}
            .stButton > button[kind="secondary"] p {{
                color: {palette["text_primary"]} !important;
                font-family: 'Space Mono', monospace !important;
                font-weight: 700 !important;
            }}
            .stButton > button[kind="secondary"]:hover {{
                background: {palette["yellow_card"]} !important;
                color: {palette["yellow_text"]} !important;
                transform: translate(-1px, -1px);
                box-shadow: 4px 4px 0px {palette["shadow_color"]} !important;
            }}
            .stButton > button[kind="secondary"]:hover p {{
                color: {palette["yellow_text"]} !important;
            }}

            /* Expander */
            [data-testid="stExpander"] {{
                background: {palette["surface"]} !important;
                border: 2px solid {palette["border"]} !important;
                border-radius: 0px !important;
                box-shadow: 4px 4px 0px {palette["shadow_color"]};
                overflow: hidden;
            }}
            [data-testid="stExpander"] details,
            [data-testid="stExpander"] summary,
            [data-testid="stExpander"] [data-testid="stExpanderDetails"] {{
                background-color: {palette["surface"]} !important;
            }}
            [data-testid="stExpander"] summary,
            [data-testid="stExpander"] summary p,
            [data-testid="stExpander"] summary svg {{
                color: {palette["text_primary"]} !important;
                font-weight: 700 !important;
            }}

            /* Alert boxes Neo-Brutalist */
            [data-testid="stAlert"] {{
                border-radius: 0px !important;
            }}
            [data-testid="stAlert"] > div,
            [data-testid="stAlertContainer"] {{
                background-color: {palette["alert_info_bg"]} !important;
                border: 2px solid {palette["alert_info_border"]} !important;
                border-radius: 0px !important;
                box-shadow: 4px 4px 0px {palette["shadow_color"]};
                color: {palette["alert_info_text"]} !important;
            }}
            [data-testid="stAlert"] p,
            [data-testid="stAlert"] span,
            [data-testid="stAlert"] svg {{
                color: {palette["alert_info_text"]} !important;
                font-weight: 600;
            }}

            [data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) > div,
            [data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {{
                background-color: {palette["alert_success_bg"]} !important;
                border-color: {palette["alert_success_border"]} !important;
            }}
            [data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) p,
            [data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) svg {{
                color: {palette["alert_success_text"]} !important;
            }}

            [data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) > div,
            [data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {{
                background-color: {palette["alert_warn_bg"]} !important;
                border-color: {palette["alert_warn_border"]} !important;
            }}
            [data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) p,
            [data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) svg {{
                color: {palette["alert_warn_text"]} !important;
            }}

            [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) > div,
            [data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {{
                background-color: {palette["alert_err_bg"]} !important;
                border-color: {palette["alert_err_border"]} !important;
            }}
            [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) p,
            [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) svg {{
                color: {palette["alert_err_text"]} !important;
            }}

            /* Tabel Rincian Neo-Brutalist */
            .rsa-table-wrap {{
                max-height: 360px;
                overflow: auto;
                border: 2px solid {palette["border"]};
                border-radius: 0px;
                background: {palette["surface"]};
                box-shadow: 5px 5px 0px {palette["shadow_color"]};
            }}
            .rsa-table {{
                width: 100%;
                border-collapse: collapse;
                font-family: 'Noto Sans', sans-serif;
                font-size: 0.9rem;
                color: {palette["text_primary"]};
            }}
            .rsa-table thead th {{
                position: sticky;
                top: 0;
                z-index: 1;
                background: {palette["table_head_bg"]};
                color: {palette["table_head_text"]};
                font-family: 'Space Mono', monospace;
                text-align: left;
                padding: 0.7rem 0.9rem;
                font-weight: 700;
                border-bottom: 2px solid {palette["border"]};
            }}
            .rsa-table tbody tr:nth-child(even) {{
                background: {palette["table_row_even"]};
            }}
            .rsa-table tbody tr:nth-child(odd) {{
                background: {palette["table_row_odd"]};
            }}
            .rsa-table tbody tr:hover {{
                background: {palette["table_row_hover"]};
            }}
            .rsa-table tbody td {{
                padding: 0.58rem 0.9rem;
                border-bottom: 1.5px solid {palette["border"]};
                color: {palette["text_primary"]};
                font-weight: 500;
            }}
            .rsa-table tbody td.num {{
                font-family: 'Space Mono', monospace;
                font-weight: 700;
            }}

            /* Kotak Diff Perubahan Kata & Hash */
            .nb-diff-box {{
                background: {palette["code_bg"]};
                border: 2px solid {palette["border"]};
                box-shadow: 4px 4px 0px {palette["shadow_color"]};
                padding: 0.9rem 1rem;
                line-height: 1.9;
                font-size: 0.98rem;
                word-wrap: break-word;
            }}
            .nb-diff-eq {{
                color: {palette["text_primary"]};
                font-weight: 500;
            }}
            .nb-diff-del {{
                background: {palette["alert_err_bg"]};
                color: {palette["alert_err_text"]};
                border: 1.5px solid {palette["border"]};
                padding: 0.1rem 0.4rem;
                text-decoration: line-through;
                font-weight: 700;
                margin: 0 0.15rem;
            }}
            .nb-diff-ins {{
                background: {palette["yellow_card"]};
                color: {palette["yellow_text"]};
                border: 1.5px solid {palette["border"]};
                padding: 0.1rem 0.4rem;
                font-weight: 700;
                margin: 0 0.15rem;
            }}
            .nb-hash-diff {{
                font-family: 'Space Mono', monospace;
                font-size: 0.88rem;
                background: {palette["code_bg"]};
                border: 2px solid {palette["border"]};
                box-shadow: 3px 3px 0px {palette["shadow_color"]};
                padding: 0.7rem 0.85rem;
                word-break: break-all;
                line-height: 1.75;
            }}
            .nb-hex-match {{
                color: {palette["text_primary"]};
                opacity: 0.75;
            }}
            .nb-hex-mismatch {{
                background: {palette["alert_err_bg"]};
                color: {palette["alert_err_text"]};
                font-weight: 700;
                padding: 0 1px;
                border-bottom: 2px solid {palette["border"]};
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_brand() -> None:
    """Menampilkan logo kotak bergaya '[</>] JEDI' di bagian atas sidebar."""
    st.markdown(
        """
        <div class="nb-brand">
            <span class="nb-brand-icon">&lt;/&gt;</span>
            <span class="nb-brand-text">RSA LAB</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero(badge: str, title: str, subtitle: str) -> None:
    """Menampilkan header halaman bergaya Neo-Brutalist ('Trainer info')."""
    st.markdown(
        f"""
        <div class="nb-page-header">
            <div class="nb-back-box" title="{html.escape(badge)}">RSA</div>
            <div>
                <h1 class="nb-page-title">{title}</h1>
                <p class="nb-page-sub">{subtitle}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_keygen_showcase(
    p: int, q: int, n: int, phi_n: int, e: int, d: int
) -> None:
    """Menampilkan kartu kuning utama (gaya 'Hillary Bale') berisi 4 kotak metrik RSA."""
    st.markdown(
        f"""
        <div class="nb-yellow-card">
            <div class="nb-yellow-header">
                <div>
                    <h3 class="nb-yellow-title">Parameter Kunci RSA Aktif</h3>
                    <p class="nb-yellow-sub">p = {p:,} &nbsp;•&nbsp; q = {q:,} &nbsp;•&nbsp; gcd(e, φ(n)) = 1</p>
                </div>
                <div class="nb-tag-row">
                    <span class="nb-tag-box">PUB ({e}, {n})</span>
                    <span class="nb-tag-box">PRIV ({d}, {n})</span>
                </div>
            </div>
            <div class="nb-stats-grid">
                <div class="nb-stat-box">
                    <div class="nb-stat-val">{n:,}</div>
                    <div class="nb-stat-lbl">Modulus (n = p × q)</div>
                </div>
                <div class="nb-stat-box">
                    <div class="nb-stat-val">{phi_n:,}</div>
                    <div class="nb-stat-lbl">Totient φ(n) = (p−1)(q−1)</div>
                </div>
                <div class="nb-stat-box">
                    <div class="nb-stat-val">{e:,}</div>
                    <div class="nb-stat-lbl">Eksponen Publik (e)</div>
                </div>
                <div class="nb-stat-box">
                    <div class="nb-stat-val">{d:,}</div>
                    <div class="nb-stat-lbl">Eksponen Privat (d)</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str) -> None:
    """Menampilkan judul bagian dalam kotak Neo-Brutalist berbayangan tegas."""
    st.markdown(f'<div class="rsa-section-title">{title}</div>', unsafe_allow_html=True)


def render_styled_table(rows: list[dict[str, Any]]) -> None:
    """Merender tabel rincian proses RSA bergaya Neo-Brutalist."""
    if not rows:
        return

    headers = list(rows[0].keys())
    head_html = "".join(f"<th>{html.escape(str(col))}</th>" for col in headers)

    body_rows: list[str] = []
    for row in rows:
        cells: list[str] = []
        for col in headers:
            val = row[col]
            cell_class = "num" if isinstance(val, int) or col == "Perhitungan" else ""
            cls_attr = f' class="{cell_class}"' if cell_class else ""
            cells.append(f"<td{cls_attr}>{html.escape(str(val))}</td>")
        body_rows.append(f"<tr>{''.join(cells)}</tr>")

    table_html = (
        '<div class="rsa-table-wrap">'
        '<table class="rsa-table">'
        f"<thead><tr>{head_html}</tr></thead>"
        f"<tbody>{''.join(body_rows)}</tbody>"
        "</table>"
        "</div>"
    )
    st.markdown(table_html, unsafe_allow_html=True)
