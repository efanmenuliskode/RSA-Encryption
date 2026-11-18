from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

# Pastikan folder induk (MATDIS) tersedia di sys.path agar modul utils dapat diimpor
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from utils.rsa_logic import decrypt_blocks, parse_ciphertext
from utils.state import init_persisted_state, sync_widget_to_state
from utils.theme import render_hero, render_section_title, render_styled_table

init_persisted_state(
    {
        "dec_ciphertext": "",
        "dec_d": 2753,
        "dec_n": 3233,
        "dec_output": None,
    }
)

render_hero(
    badge="Matematika Diskrit • Kriptografi Asimetris",
    title="Dekripsi Pesan RSA",
    subtitle=(
        "Masukkan Ciphertext beserta pasangan Private Key (d, n) untuk memulihkan pesan asli "
        "menggunakan perhitungan M = Cᵈ mod n."
    ),
)

with st.sidebar:
    st.markdown("### ℹ️ Panduan Dekripsi")
    st.markdown(
        """
        1. Tempel **Ciphertext** berupa deretan angka yang dipisahkan spasi (atau koma).
        2. Masukkan nilai eksponen privat **$d$** dan modulus **$n$** dari halaman Enkripsi.
        3. Klik **Dekripsi Pesan** untuk menghitung $M = C^d \\bmod n$ dan mengubahnya kembali menjadi teks.
        """
    )

# --- Bagian 1: Input Parameter Dekripsi ---
render_section_title("1. Input Ciphertext & Private Key")

with st.container(border=True):
    raw_ciphertext = st.text_area(
        "Ciphertext",
        value=st.session_state["dec_ciphertext"],
        placeholder="Masukkan deretan angka ciphertext dipisahkan spasi, contoh: 2790 2412 1992",
        height=130,
        key="_widget_dec_ciphertext",
        on_change=sync_widget_to_state,
        args=("_widget_dec_ciphertext", "dec_ciphertext"),
    )
    st.session_state["dec_ciphertext"] = raw_ciphertext

    col_d, col_n = st.columns(2)
    with col_d:
        d_val = st.number_input(
            "Eksponen Privat (d)",
            min_value=1,
            value=st.session_state["dec_d"],
            step=1,
            format="%d",
            key="_widget_dec_d",
            on_change=sync_widget_to_state,
            args=("_widget_dec_d", "dec_d", int),
            help="Masukkan nilai eksponen privat d dari Private Key (d, n).",
        )
        st.session_state["dec_d"] = int(d_val)

    with col_n:
        n_val = st.number_input(
            "Modulus (n)",
            min_value=2,
            value=st.session_state["dec_n"],
            step=1,
            format="%d",
            key="_widget_dec_n",
            on_change=sync_widget_to_state,
            args=("_widget_dec_n", "dec_n", int),
            help="Masukkan nilai modulus n = p × q dari kunci RSA.",
        )
        st.session_state["dec_n"] = int(n_val)

    decrypt_clicked = st.button("🔓 Dekripsi Pesan", type="primary")

# --- Bagian 2: Proses & Hasil Dekripsi ---
render_section_title("2. Hasil Dekripsi")

if decrypt_clicked:
    try:
        blocks = parse_ciphertext(raw_ciphertext)
        plaintext, details = decrypt_blocks(blocks, int(d_val), int(n_val))
    except ValueError as exc:
        st.session_state["dec_output"] = None
        st.error(str(exc))
    else:
        st.session_state["dec_output"] = {
            "blocks_count": len(blocks),
            "plaintext": plaintext,
            "details": details,
        }

dec_output = st.session_state.get("dec_output")
if dec_output is not None:
    st.success(f"Dekripsi berhasil untuk {dec_output['blocks_count']} blok ciphertext!")

    with st.container(border=True):
        st.markdown('<span class="nb-mint-badge">📄 PESAN ASLI (PLAINTEXT)</span>', unsafe_allow_html=True)
        st.code(dec_output["plaintext"], language=None)

    with st.expander("🔍 Lihat Rincian Proses Dekripsi per Karakter (M = Cᵈ mod n)", expanded=True):
        render_styled_table(dec_output["details"])
elif not decrypt_clicked:
    st.info("Isi Ciphertext, nilai $d$, dan nilai $n$ di atas lalu klik tombol **Dekripsi Pesan**.")
