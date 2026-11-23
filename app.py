from __future__ import annotations

import streamlit as st

from utils.rsa_logic import (
    encrypt_text,
    format_ciphertext,
    generate_keys,
    suggest_valid_e,
    validate_rsa_parameters,
)
from utils.state import init_persisted_state, sync_widget_to_state
from utils.theme import (
    apply_modern_blue_theme,
    render_hero,
    render_keygen_showcase,
    render_section_title,
    render_sidebar_brand,
    render_styled_table,
)

st.set_page_config(
    page_title="Dashboard RSA — Enkripsi, Dekripsi & Digital Signature",
    page_icon="🔐",
    layout="wide",
)

init_persisted_state({"ui_dark_mode": False})

with st.sidebar:
    render_sidebar_brand()

_, top_right = st.columns([10, 1.2], vertical_alignment="center")
with top_right:
    theme_icon = "🌙" if st.session_state["ui_dark_mode"] else "☀️"
    dark_mode = st.toggle(
        theme_icon,
        value=st.session_state["ui_dark_mode"],
        key="_widget_ui_dark_mode",
        on_change=sync_widget_to_state,
        args=("_widget_ui_dark_mode", "ui_dark_mode", bool),
        help="Ganti tema Terang (☀️) / Gelap (🌙).",
    )
    st.session_state["ui_dark_mode"] = bool(dark_mode)

apply_modern_blue_theme(dark_mode=st.session_state["ui_dark_mode"])


def render_enkripsi_page() -> None:
    """Merender halaman utama (Enkripsi & Key Generation RSA)."""
    init_persisted_state(
        {
            "rsa_p": 61,
            "rsa_q": 53,
            "rsa_e": 17,
            "rsa_plaintext": "",
            "rsa_enc_output": None,
        }
    )

    render_hero(
        badge="Matematika Diskrit • Kriptografi Asimetris",
        title="Enkripsi & Keygen RSA",
        subtitle=(
            "Atur bilangan prima p, q, dan eksponen publik e untuk menghasilkan pasangan kunci RSA "
            "serta mengenkripsi pesan secara interaktif."
        ),
    )

    with st.sidebar:
        st.markdown("### ℹ️ Panduan Enkripsi")
        st.markdown(
            """
            1. Masukkan dua bilangan prima berbeda **$p$** dan **$q$**.
            2. Masukkan eksponen publik **$e$** dengan syarat $1 < e < \\phi(n)$ dan $\\gcd(e, \\phi(n)) = 1$.
            3. Pastikan $n = p \\times q$ lebih besar dari kode ASCII karakter (disarankan **$n > 127$**).
            4. Salin **Private Key** $(d, n)$ dan **Ciphertext** ke halaman **Dekripsi**.
            """
        )

    # --- Bagian 1: Input Parameter Utama ---
    render_section_title("1. Input Parameter Kunci")
    with st.container(border=True):
        col_p, col_q, col_e = st.columns(3)

        with col_p:
            p = st.number_input(
                "Bilangan Prima (p)",
                min_value=2,
                value=st.session_state["rsa_p"],
                step=1,
                format="%d",
                key="_widget_rsa_p",
                on_change=sync_widget_to_state,
                args=("_widget_rsa_p", "rsa_p", int),
                help="Masukkan bilangan prima pertama (contoh: 61).",
            )
            st.session_state["rsa_p"] = int(p)

        with col_q:
            q = st.number_input(
                "Bilangan Prima (q)",
                min_value=2,
                value=st.session_state["rsa_q"],
                step=1,
                format="%d",
                key="_widget_rsa_q",
                on_change=sync_widget_to_state,
                args=("_widget_rsa_q", "rsa_q", int),
                help="Masukkan bilangan prima kedua yang berbeda dari p (contoh: 53).",
            )
            st.session_state["rsa_q"] = int(q)

        with col_e:
            e = st.number_input(
                "Eksponen Publik (e)",
                min_value=2,
                value=st.session_state["rsa_e"],
                step=1,
                format="%d",
                key="_widget_rsa_e",
                on_change=sync_widget_to_state,
                args=("_widget_rsa_e", "rsa_e", int),
                help="Harus memenuhi 1 < e < φ(n) dan gcd(e, φ(n)) = 1 (contoh: 17).",
            )
            st.session_state["rsa_e"] = int(e)

    p_int, q_int, e_int = int(p), int(q), int(e)
    params_valid, validation_errors = validate_rsa_parameters(p_int, q_int, e_int)

    keys = None
    if not params_valid:
        for err in validation_errors:
            st.error(err)

        if p_int != q_int:
            phi_preview = (p_int - 1) * (q_int - 1)
            if not any("bukan bilangan prima" in msg for msg in validation_errors) and phi_preview > 2:
                suggestions = suggest_valid_e(phi_preview)
                if suggestions:
                    st.info(
                        f"Saran nilai eksponen publik **$e$** yang valid untuk $\\phi(n) = {phi_preview}$: "
                        + ", ".join(f"`{val}`" for val in suggestions)
                    )
    else:
        keys = generate_keys(p_int, q_int, e_int)

    # --- Bagian 2: Pembuatan & Tampilan Kunci ---
    render_section_title("2. Key Generation")

    if keys is None:
        st.warning("Perbaiki parameter $p$, $q$, dan $e$ di atas agar kunci RSA dapat dihitung.")
    else:
        n = keys["n"]
        phi_n = keys["phi_n"]
        d = keys["d"]

        if n <= 127:
            st.warning(
                f"Nilai modulus **$n = {n} \\le 127$**. Nilai ini terlalu kecil untuk menampung semua "
                "karakter ASCII standar (0–127). Pertimbangkan memilih bilangan prima $p$ dan $q$ yang lebih besar."
            )

        render_keygen_showcase(p_int, q_int, n, phi_n, e_int, d)

        pub_col, priv_col = st.columns(2)
        with pub_col:
            with st.container(border=True):
                st.markdown('<span class="nb-lavender-badge">★ PUBLIC KEY (e, n)</span>', unsafe_allow_html=True)
                st.caption("Digunakan untuk proses **enkripsi**.")
                st.code(f"({e_int}, {n})", language=None)
                sub_e, sub_n1 = st.columns(2)
                with sub_e:
                    st.caption("Nilai `e`")
                    st.code(str(e_int), language=None)
                with sub_n1:
                    st.caption("Nilai `n`")
                    st.code(str(n), language=None)

        with priv_col:
            with st.container(border=True):
                st.markdown('<span class="nb-mint-badge">🔑 PRIVATE KEY (d, n)</span>', unsafe_allow_html=True)
                st.caption("Salin nilai `d` dan `n` ini ke halaman **Dekripsi**.")
                st.code(f"({d}, {n})", language=None)
                sub_d, sub_n2 = st.columns(2)
                with sub_d:
                    st.caption("Nilai `d` (klik ikon salin)")
                    st.code(str(d), language=None)
                with sub_n2:
                    st.caption("Nilai `n` (klik ikon salin)")
                    st.code(str(n), language=None)

    # --- Bagian 3: Proses & Hasil Enkripsi ---
    render_section_title("3. Enkripsi Pesan")

    with st.container(border=True):
        plaintext = st.text_area(
            "Pesan Asli (Plaintext)",
            value=st.session_state["rsa_plaintext"],
            placeholder="Masukkan teks yang ingin dienkripsi, contoh: Halo Matdis!",
            height=120,
            key="_widget_rsa_plaintext",
            on_change=sync_widget_to_state,
            args=("_widget_rsa_plaintext", "rsa_plaintext"),
        )
        st.session_state["rsa_plaintext"] = plaintext

        encrypt_clicked = st.button("🔒 Enkripsi Pesan", type="primary")

    if encrypt_clicked:
        if keys is None:
            st.session_state["rsa_enc_output"] = None
            st.error("Enkripsi dibatalkan karena parameter kunci RSA (p, q, e) belum valid.")
        elif not plaintext:
            st.session_state["rsa_enc_output"] = None
            st.warning("Teks pesan asli (Plaintext) masih kosong. Silakan masukkan teks terlebih dahulu.")
        else:
            try:
                blocks, details = encrypt_text(plaintext, e_int, keys["n"])
            except ValueError as exc:
                st.session_state["rsa_enc_output"] = None
                st.error(str(exc))
            else:
                st.session_state["rsa_enc_output"] = {
                    "blocks": blocks,
                    "formats": format_ciphertext(blocks),
                    "details": details,
                }

    enc_output = st.session_state.get("rsa_enc_output")
    if enc_output is not None:
        blocks = enc_output["blocks"]
        formats = enc_output["formats"]
        details = enc_output["details"]

        st.success(f"Enkripsi berhasil untuk {len(blocks)} karakter!")

        with st.container(border=True):
            st.markdown('<span class="nb-lavender-badge">📦 HASIL AKHIR CIPHERTEXT</span>', unsafe_allow_html=True)
            st.caption(
                "Format deretan angka dipisahkan spasi (gunakan tombol salin di kanan atas blok kode "
                "lalu tempel ke halaman **Dekripsi**):"
            )
            st.code(formats["space"], language=None)

            with st.expander("Format Ciphertext Alternatif (Koma, Hex, Base64)"):
                st.markdown("**Dipisahkan Koma:**")
                st.code(formats["comma"], language=None)
                st.markdown("**Heksadesimal (per blok):**")
                st.code(formats["hex"], language=None)
                st.markdown("**Base64 (dari deretan angka):**")
                st.code(formats["base64"], language=None)

        st.markdown("#### 🧮 Rincian Konversi ASCII & Perhitungan Enkripsi ($C = M^e \\bmod n$)")
        render_styled_table(details)


enkripsi_page = st.Page(
    render_enkripsi_page,
    title="Enkripsi",
    icon="🔐",
    default=True,
)
dekripsi_page = st.Page(
    "pages/2_Dekripsi.py",
    title="Dekripsi",
    icon="🔓",
)
signature_page = st.Page(
    "pages/3_Verifikasi_Signature.py",
    title="Verifikasi Signature",
    icon="✍️",
)

pg = st.navigation([enkripsi_page, dekripsi_page, signature_page])
pg.run()
