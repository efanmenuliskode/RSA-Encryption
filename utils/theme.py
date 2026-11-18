from __future__ import annotations

import html
from typing import Any

import streamlit as st

NOTO_SANS_FONT_URL = (
    "https://fonts.googleapis.com/css2?family=Noto+Sans:ital,wght@0,100..900;1,100..900&display=swap"
)


def apply_modern_blue_theme(dark_mode: bool = False) -> None:
    """Menerapkan tema UI/UX modern bernuansa biru (Light/Dark) dan font Noto Sans."""
    if dark_mode:
        palette = {
            "app_bg": "linear-gradient(180deg, #061021 0%, #0A192F 55%, #0D2140 100%)",
            "header_bg": "rgba(6, 16, 33, 0.88)",
            "sidebar_bg": "linear-gradient(180deg, #071428 0%, #0B1D39 100%)",
            "surface": "#0F2444",
            "surface_alt": "#0A1B36",
            "input_bg": "#08162D",
            "input_step_bg": "#132D54",
            "code_bg": "#071326",
            "inline_code_bg": "#132D54",
            "inline_code_text": "#93C5FD",
            "inline_code_border": "#1E40AF",
            "text_primary": "#EAF2FF",
            "text_secondary": "#93C5FD",
            "text_muted": "#7AA8E8",
            "border": "#1E3A63",
            "input_border": "#254B82",
            "hero_bg": "linear-gradient(135deg, #071A38 0%, #1E40AF 58%, #0369A1 100%)",
            "hero_border": "rgba(56, 189, 248, 0.28)",
            "hero_shadow": "0 14px 32px rgba(2, 132, 199, 0.22)",
            "card_shadow": "0 8px 22px rgba(2, 10, 24, 0.45)",
            "accent": "#3B82F6",
            "btn_bg": "linear-gradient(135deg, #3B82F6 0%, #1D4ED8 100%)",
            "nav_hover": "rgba(59, 130, 246, 0.16)",
            "nav_text": "#C7DFFF",
            "divider": "#1E3A63",
            "topbar_bg": "rgba(15, 36, 68, 0.90)",
            "alert_info_bg": "#0D274D",
            "alert_info_border": "#3B82F6",
            "alert_info_text": "#DBEAFE",
            "alert_success_bg": "#092D36",
            "alert_success_border": "#06B6D4",
            "alert_success_text": "#CFFAFE",
            "alert_warn_bg": "#2B2212",
            "alert_warn_border": "#F59E0B",
            "alert_warn_text": "#FEF3C7",
            "alert_err_bg": "#331424",
            "alert_err_border": "#EF4444",
            "alert_err_text": "#FEE2E2",
            "table_head_bg": "#112D57",
            "table_head_text": "#DBEAFE",
            "table_row_even": "#0C1E3A",
            "table_row_odd": "#0F2444",
            "table_row_hover": "#163461",
        }
    else:
        palette = {
            "app_bg": "linear-gradient(180deg, #EEF5FF 0%, #F7FAFF 45%, #FFFFFF 100%)",
            "header_bg": "rgba(238, 245, 255, 0.88)",
            "sidebar_bg": "linear-gradient(180deg, #E6F0FE 0%, #F1F6FF 100%)",
            "surface": "#FFFFFF",
            "surface_alt": "#F8FBFF",
            "input_bg": "#FFFFFF",
            "input_step_bg": "#EFF6FF",
            "code_bg": "#F8FBFF",
            "inline_code_bg": "#E8F1FD",
            "inline_code_text": "#1E3A8A",
            "inline_code_border": "#BFDBFE",
            "text_primary": "#0F294A",
            "text_secondary": "#3B5B8C",
            "text_muted": "#5374A6",
            "border": "#C7DCFA",
            "input_border": "#BFDBFE",
            "hero_bg": "linear-gradient(135deg, #0B2545 0%, #1D4ED8 58%, #0284C7 100%)",
            "hero_border": "rgba(255, 255, 255, 0.18)",
            "hero_shadow": "0 12px 28px rgba(29, 78, 216, 0.18)",
            "card_shadow": "0 6px 18px rgba(15, 41, 74, 0.06)",
            "accent": "#2563EB",
            "btn_bg": "linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%)",
            "nav_hover": "rgba(37, 99, 235, 0.10)",
            "nav_text": "#0F294A",
            "divider": "#D6E5FB",
            "topbar_bg": "rgba(255, 255, 255, 0.88)",
            "alert_info_bg": "#EFF6FF",
            "alert_info_border": "#3B82F6",
            "alert_info_text": "#1E3A8A",
            "alert_success_bg": "#ECFDF5",
            "alert_success_border": "#10B981",
            "alert_success_text": "#065F46",
            "alert_warn_bg": "#FFFBEB",
            "alert_warn_border": "#F59E0B",
            "alert_warn_text": "#92400E",
            "alert_err_bg": "#FEF2F2",
            "alert_err_border": "#EF4444",
            "alert_err_text": "#991B1B",
            "table_head_bg": "#DBEAFE",
            "table_head_text": "#0F294A",
            "table_row_even": "#F8FBFF",
            "table_row_odd": "#FFFFFF",
            "table_row_hover": "#EFF6FF",
        }

    st.markdown(
        f"""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="{NOTO_SANS_FONT_URL}" rel="stylesheet">
        <style>
            @import url('{NOTO_SANS_FONT_URL}');

            :root {{
                --rsa-surface: {palette["surface"]};
                --rsa-border: {palette["border"]};
                --rsa-text-primary: {palette["text_primary"]};
                --rsa-text-secondary: {palette["text_secondary"]};
                --rsa-accent: {palette["accent"]};
                --rsa-table-head-bg: {palette["table_head_bg"]};
                --rsa-table-head-text: {palette["table_head_text"]};
                --rsa-table-row-even: {palette["table_row_even"]};
                --rsa-table-row-odd: {palette["table_row_odd"]};
                --rsa-table-row-hover: {palette["table_row_hover"]};
            }}

            /* Header bar bawaan Streamlit */
            [data-testid="stHeader"] {{
                background: {palette["header_bg"]} !important;
                backdrop-filter: blur(8px);
            }}
            [data-testid="stHeader"] button,
            [data-testid="stHeader"] svg {{
                color: {palette["text_primary"]} !important;
            }}

            /* Latar utama aplikasi */
            .stApp {{
                background: {palette["app_bg"]};
                color: {palette["text_primary"]};
                font-family: 'Noto Sans', sans-serif;
            }}

            /* Terapkan Noto Sans pada elemen teks & kontrol tanpa merusak icon font bawaan Streamlit */
            .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
            .stApp p, .stApp label, .stApp li,
            .stApp input, .stApp textarea, .stApp select,
            .stApp button,
            .stApp [data-testid="stMarkdownContainer"],
            .stApp [data-testid="stMetricLabel"],
            .stApp [data-testid="stMetricValue"],
            .stApp [data-testid="stCaptionContainer"],
            [data-testid="stSidebar"] [data-testid="stSidebarNavLink"] span,
            [data-testid="stSidebar"] .stMarkdown {{
                font-family: 'Noto Sans', sans-serif !important;
            }}

            .stApp p, .stApp li, .stApp label,
            .stApp [data-testid="stMarkdownContainer"] {{
                color: {palette["text_primary"]};
            }}
            .stApp h1, .stApp h2, .stApp h3, .stApp h4 {{
                color: {palette["text_primary"]};
            }}
            .stApp [data-testid="stCaptionContainer"] p {{
                color: {palette["text_secondary"]} !important;
            }}
            .stApp [data-testid="stTooltipIcon"] svg,
            .stApp [data-testid="stWidgetLabel"] svg {{
                color: {palette["text_secondary"]} !important;
            }}

            /* Inline code (e.g. `(e, n)`, `d`, `n`) */
            .stApp :not(pre) > code {{
                font-family: ui-monospace, 'Cascadia Code', 'Fira Code', monospace !important;
                background-color: {palette["inline_code_bg"]} !important;
                color: {palette["inline_code_text"]} !important;
                border: 1px solid {palette["inline_code_border"]} !important;
                border-radius: 6px !important;
                padding: 0.1rem 0.42rem !important;
            }}

            /* Blok kode st.code() */
            .stApp pre,
            .stApp [data-testid="stCode"] pre,
            .stApp [data-testid="stCode"] code {{
                font-family: ui-monospace, 'Cascadia Code', 'Fira Code', monospace !important;
                background-color: transparent !important;
                color: {palette["text_primary"]} !important;
                border: none !important;
            }}
            [data-testid="stCode"] {{
                border: 1px solid {palette["border"]} !important;
                border-radius: 10px !important;
                background-color: {palette["code_bg"]} !important;
            }}
            [data-testid="stCode"] button {{
                color: {palette["text_secondary"]} !important;
            }}

            /* Bilah kontrol tema atas */
            .rsa-topbar-pill {{
                display: inline-flex;
                align-items: center;
                gap: 0.45rem;
                background: {palette["topbar_bg"]};
                border: 1px solid {palette["border"]};
                color: {palette["text_secondary"]};
                padding: 0.35rem 0.85rem;
                border-radius: 999px;
                font-size: 0.82rem;
                font-weight: 600;
            }}

            /* Hero Banner modern */
            .rsa-hero {{
                background: {palette["hero_bg"]};
                color: #FFFFFF;
                padding: 1.5rem 1.85rem;
                border-radius: 16px;
                margin-top: 0.35rem;
                margin-bottom: 1.25rem;
                box-shadow: {palette["hero_shadow"]};
                border: 1px solid {palette["hero_border"]};
            }}
            .rsa-hero-badge {{
                display: inline-block;
                background: rgba(255, 255, 255, 0.16);
                color: #E0F2FE;
                padding: 0.22rem 0.75rem;
                border-radius: 999px;
                font-size: 0.75rem;
                font-weight: 600;
                letter-spacing: 0.06em;
                text-transform: uppercase;
                margin-bottom: 0.5rem;
            }}
            .rsa-hero h1 {{
                color: #FFFFFF !important;
                font-size: 1.9rem !important;
                font-weight: 700 !important;
                margin: 0 0 0.35rem 0 !important;
                line-height: 1.2 !important;
            }}
            .rsa-hero p {{
                color: #DBEAFE !important;
                font-size: 0.96rem !important;
                font-weight: 400 !important;
                margin: 0 !important;
            }}

            /* Sidebar biru modern */
            [data-testid="stSidebar"] {{
                background: {palette["sidebar_bg"]};
                border-right: 1px solid {palette["border"]};
            }}
            [data-testid="stSidebar"] p,
            [data-testid="stSidebar"] li,
            [data-testid="stSidebar"] h1,
            [data-testid="stSidebar"] h2,
            [data-testid="stSidebar"] h3 {{
                color: {palette["text_primary"]} !important;
            }}
            [data-testid="stSidebarNavLink"] {{
                border-radius: 10px;
                margin: 0.18rem 0.35rem;
                transition: background-color 0.15s ease;
            }}
            [data-testid="stSidebarNavLink"] span {{
                color: {palette["nav_text"]} !important;
            }}
            [data-testid="stSidebarNavLink"]:hover {{
                background-color: {palette["nav_hover"]};
            }}
            [data-testid="stSidebarNavLink"][aria-current="page"] {{
                background: {palette["btn_bg"]};
                box-shadow: 0 4px 12px rgba(37, 99, 235, 0.30);
            }}
            [data-testid="stSidebarNavLink"][aria-current="page"] span {{
                color: #FFFFFF !important;
                font-weight: 600 !important;
            }}

            /* Heading bagian */
            .rsa-section-title {{
                color: {palette["text_primary"]};
                font-size: 1.25rem;
                font-weight: 700;
                margin: 0.4rem 0 0.75rem 0;
                padding-left: 0.75rem;
                border-left: 4px solid {palette["accent"]};
            }}

            /* Divider */
            .stApp hr {{
                border-color: {palette["divider"]} !important;
            }}

            /* Kartu Metric */
            [data-testid="stMetric"] {{
                background: {palette["surface"]};
                border: 1px solid {palette["border"]};
                border-top: 4px solid {palette["accent"]};
                border-radius: 14px;
                padding: 0.9rem 1.1rem;
                box-shadow: {palette["card_shadow"]};
            }}
            [data-testid="stMetricLabel"] p {{
                color: {palette["text_secondary"]} !important;
                font-size: 0.88rem !important;
                font-weight: 500 !important;
            }}
            [data-testid="stMetricValue"] {{
                color: {palette["text_primary"]} !important;
                font-weight: 700 !important;
            }}

            /* Kartu Container berbingkai (Public/Private Key) */
            [data-testid="stVerticalBlockBorderWrapper"] {{
                background: {palette["surface"]};
                border-color: {palette["border"]} !important;
                border-radius: 14px !important;
                box-shadow: {palette["card_shadow"]};
            }}

            /* Input teks & angka */
            .stNumberInput input, .stTextArea textarea {{
                background-color: {palette["input_bg"]} !important;
                border: 1.5px solid {palette["input_border"]} !important;
                border-radius: 10px !important;
                color: {palette["text_primary"]} !important;
            }}
            .stNumberInput input::placeholder, .stTextArea textarea::placeholder {{
                color: {palette["text_muted"]} !important;
                opacity: 0.85 !important;
            }}
            [data-testid="stNumberInputContainer"] {{
                background-color: {palette["input_bg"]} !important;
                border-radius: 10px !important;
            }}
            [data-testid="stNumberInputStepDown"],
            [data-testid="stNumberInputStepUp"] {{
                background-color: {palette["input_step_bg"]} !important;
                color: {palette["text_primary"]} !important;
                border-color: {palette["input_border"]} !important;
            }}
            .stNumberInput input:focus, .stTextArea textarea:focus {{
                border-color: {palette["accent"]} !important;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.22) !important;
            }}

            /* Tombol utama */
            .stButton > button[kind="primary"] {{
                background: {palette["btn_bg"]} !important;
                color: #FFFFFF !important;
                border: none !important;
                border-radius: 10px !important;
                padding: 0.55rem 1.4rem !important;
                font-size: 0.98rem !important;
                font-weight: 600 !important;
                box-shadow: 0 6px 16px rgba(37, 99, 235, 0.28) !important;
                transition: transform 0.12s ease, box-shadow 0.12s ease !important;
            }}
            .stButton > button[kind="primary"]:hover {{
                transform: translateY(-1px);
                box-shadow: 0 8px 22px rgba(37, 99, 235, 0.40) !important;
            }}

            /* Expander */
            [data-testid="stExpander"] {{
                background: {palette["surface"]} !important;
                border: 1px solid {palette["border"]} !important;
                border-radius: 12px !important;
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
                font-weight: 600 !important;
            }}

            /* Alert boxes (st.success, st.info, st.warning, st.error) */
            [data-testid="stAlert"] {{
                border-radius: 12px !important;
            }}
            [data-testid="stAlert"] > div,
            [data-testid="stAlertContainer"] {{
                background-color: {palette["alert_info_bg"]} !important;
                border: 1px solid {palette["alert_info_border"]} !important;
                border-radius: 12px !important;
                color: {palette["alert_info_text"]} !important;
            }}
            [data-testid="stAlert"] p,
            [data-testid="stAlert"] span,
            [data-testid="stAlert"] svg {{
                color: {palette["alert_info_text"]} !important;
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

            /* Tabel Rincian Kustom (mengikuti Light/Dark Blue Theme) */
            .rsa-table-wrap {{
                max-height: 360px;
                overflow: auto;
                border: 1px solid var(--rsa-border);
                border-radius: 12px;
                background: var(--rsa-surface);
                box-shadow: {palette["card_shadow"]};
            }}
            .rsa-table {{
                width: 100%;
                border-collapse: collapse;
                font-family: 'Noto Sans', sans-serif;
                font-size: 0.9rem;
                color: var(--rsa-text-primary);
            }}
            .rsa-table thead th {{
                position: sticky;
                top: 0;
                z-index: 1;
                background: var(--rsa-table-head-bg);
                color: var(--rsa-table-head-text);
                text-align: left;
                padding: 0.7rem 0.9rem;
                font-weight: 700;
                border-bottom: 1px solid var(--rsa-border);
            }}
            .rsa-table tbody tr:nth-child(even) {{
                background: var(--rsa-table-row-even);
            }}
            .rsa-table tbody tr:nth-child(odd) {{
                background: var(--rsa-table-row-odd);
            }}
            .rsa-table tbody tr:hover {{
                background: var(--rsa-table-row-hover);
            }}
            .rsa-table tbody td {{
                padding: 0.58rem 0.9rem;
                border-bottom: 1px solid var(--rsa-border);
                color: var(--rsa-text-primary);
            }}
            .rsa-table tbody td.num {{
                font-family: ui-monospace, 'Cascadia Code', 'Fira Code', monospace;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(badge: str, title: str, subtitle: str) -> None:
    """Menampilkan banner header biru modern di bagian atas halaman."""
    st.markdown(
        f"""
        <div class="rsa-hero">
            <div class="rsa-hero-badge">{badge}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str) -> None:
    """Menampilkan judul sub-bagian dengan aksen garis biru di kiri."""
    st.markdown(f'<div class="rsa-section-title">{title}</div>', unsafe_allow_html=True)


def render_styled_table(rows: list[dict[str, Any]]) -> None:
    """Merender tabel rincian proses RSA yang selaras dengan Light/Dark Blue Theme."""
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
