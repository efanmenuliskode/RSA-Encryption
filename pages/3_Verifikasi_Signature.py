from __future__ import annotations

import html
import sys
from pathlib import Path

import streamlit as st

# Pastikan folder induk (MATDIS) tersedia di sys.path agar modul utils dapat diimpor
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from utils.rsa_logic import (
    compute_sha256,
    detect_word_changes,
    generate_keys,
    parse_ciphertext,
    sign_message_sha256,
    validate_rsa_parameters,
    verify_signature_sha256,
)
from utils.state import init_persisted_state, sync_widget_to_state
from utils.theme import render_hero, render_section_title, render_styled_table

init_persisted_state(
    {
        "sig_source_text": "",
        "sig_d": 2753,
        "sig_n": 3233,
        "sig_auto_fill": True,
        "sig_output": None,
        "ver_user_text": "",
        "ver_signature": "",
        "ver_e": 17,
        "ver_n": 3233,
        "ver_reference_text": "",
        "ver_output": None,
    }
)


def _set_persisted_and_widget(state_key: str, widget_key: str, value: object) -> None:
    """Memperbarui state permanen sekaligus state widget agar UI langsung sinkron."""
    st.session_state[state_key] = value
    st.session_state[widget_key] = value


def _render_hash_comparison_html(target_hash: str, reference_hash: str) -> str:
    """Membangun HTML perbandingan karakter hex hash untuk menyoroti posisi yang berbeda."""
    parts: list[str] = []
    for idx, ch in enumerate(target_hash):
        escaped = html.escape(ch)
        is_match = idx < len(reference_hash) and ch == reference_hash[idx]
        cls = "nb-hex-match" if is_match else "nb-hex-mismatch"
        parts.append(f'<span class="{cls}">{escaped}</span>')
    return f'<div class="nb-hash-diff">{"".join(parts)}</div>'


def _render_word_diff_html(tokens: list[tuple[str, str]]) -> str:
    """Membangun HTML visual diff kata-kata yang berubah, dihapus, atau ditambahkan."""
    chunks: list[str] = []
    for op, text in tokens:
        escaped = html.escape(text)
        if op == "equal":
            chunks.append(f'<span class="nb-diff-eq">{escaped}</span>')
        elif op == "delete":
            chunks.append(f'<span class="nb-diff-del">− {escaped}</span>')
        elif op == "insert":
            chunks.append(f'<span class="nb-diff-ins">+ {escaped}</span>')
    return f'<div class="nb-diff-box">{" ".join(chunks)}</div>'


render_hero(
    badge="Matematika Diskrit • SHA-256 & RSA Signature",
    title="Verifikasi Digital Signature",
    subtitle=(
        "Hasilkan tanda tangan digital menggunakan hash SHA-256 dan Private Key (d, n), "
        "lalu verifikasi keaslian pesan serta deteksi perubahan kata dengan Public Key (e, n)."
    ),
)

with st.sidebar:
    st.markdown("### ℹ️ Panduan Digital Signature")
    st.markdown(
        """
        1. **Buat Signature:** Masukkan kata/pesan asli, lalu klik **Buat Digital Signature** untuk menghitung hash **SHA-256** dan menandatanganinya dengan **Private Key** $(d, n)$.
        2. **Uji Kata Input:** Pada bagian **Verifikasi**, masukkan kata atau pesan yang ingin diperiksa (coba ubah satu kata saja).
        3. **Verifikasi:** Klik **Verifikasi Signature** untuk mencocokkan **SHA-256** kata input dengan hasil dekripsi signature $S^e \\bmod n$.
        4. **Deteksi Perubahan:** Jika kata berubah, status menjadi **TIDAK VALID**, hash SHA-256 berubah drastis (*Avalanche Effect*), dan kata yang berubah langsung disorot.
        """
    )

# --- Bagian 1: Buat Digital Signature (Signing SHA-256 + RSA) ---
render_section_title("1. Buat Digital Signature (SHA-256 + Private Key)")

action_col1, action_col2 = st.columns([1, 1])
with action_col1:
    if st.button("🔄 Ambil Kunci dari Halaman Enkripsi", use_container_width=True):
        p_page1 = st.session_state.get("rsa_p")
        q_page1 = st.session_state.get("rsa_q")
        e_page1 = st.session_state.get("rsa_e")
        if p_page1 is None or q_page1 is None or e_page1 is None:
            st.warning("Parameter kunci di halaman Enkripsi belum diinisialisasi.")
        else:
            valid, errs = validate_rsa_parameters(int(p_page1), int(q_page1), int(e_page1))
            if not valid:
                st.error("Kunci di halaman Enkripsi belum valid: " + " ".join(errs))
            else:
                k = generate_keys(int(p_page1), int(q_page1), int(e_page1))
                _set_persisted_and_widget("sig_d", "_widget_sig_d", int(k["d"]))
                _set_persisted_and_widget("sig_n", "_widget_sig_n", int(k["n"]))
                _set_persisted_and_widget("ver_e", "_widget_ver_e", int(k["e"]))
                _set_persisted_and_widget("ver_n", "_widget_ver_n", int(k["n"]))
                st.rerun()

with action_col2:
    if st.button("✨ Muat Contoh Kalimat Uji", use_container_width=True):
        sample_msg = "Saya menyetujui pengiriman tugas Matematika Diskrit hari ini"
        _set_persisted_and_widget("sig_source_text", "_widget_sig_source_text", sample_msg)
        st.rerun()

with st.container(border=True):
    source_text = st.text_area(
        "Kata / Pesan Asli (untuk Ditandatangani)",
        value=st.session_state["sig_source_text"],
        placeholder="Masukkan kata atau kalimat asli, contoh: Dokumen ini asli dan sah",
        height=110,
        key="_widget_sig_source_text",
        on_change=sync_widget_to_state,
        args=("_widget_sig_source_text", "sig_source_text"),
    )
    st.session_state["sig_source_text"] = source_text

    if source_text:
        st.caption(f"Preview Hash SHA-256 ({len(source_text.split())} kata):")
        st.code(compute_sha256(source_text), language=None)

    col_sd, col_sn = st.columns(2)
    with col_sd:
        sig_d = st.number_input(
            "Eksponen Privat (d)",
            min_value=1,
            value=st.session_state["sig_d"],
            step=1,
            format="%d",
            key="_widget_sig_d",
            on_change=sync_widget_to_state,
            args=("_widget_sig_d", "sig_d", int),
            help="Eksponen privat d dari Private Key (d, n) untuk membuat signature.",
        )
        st.session_state["sig_d"] = int(sig_d)

    with col_sn:
        sig_n = st.number_input(
            "Modulus (n)",
            min_value=2,
            value=st.session_state["sig_n"],
            step=1,
            format="%d",
            key="_widget_sig_n",
            on_change=sync_widget_to_state,
            args=("_widget_sig_n", "sig_n", int),
            help="Modulus n = p × q (harus > 102 agar dapat menandatangani karakter hex SHA-256).",
        )
        st.session_state["sig_n"] = int(sig_n)

    auto_fill = st.checkbox(
        "Otomatis salin Digital Signature, Modulus (n), dan pesan ke form Verifikasi di bawah",
        value=st.session_state["sig_auto_fill"],
        key="_widget_sig_auto_fill",
        on_change=sync_widget_to_state,
        args=("_widget_sig_auto_fill", "sig_auto_fill", bool),
    )
    st.session_state["sig_auto_fill"] = bool(auto_fill)

    sign_clicked = st.button("✍️ Buat Digital Signature", type="primary")

if sign_clicked:
    try:
        sig_result = sign_message_sha256(source_text, int(sig_d), int(sig_n))
    except ValueError as exc:
        st.session_state["sig_output"] = None
        st.error(str(exc))
    else:
        st.session_state["sig_output"] = sig_result
        if auto_fill:
            _set_persisted_and_widget(
                "ver_signature", "_widget_ver_signature", sig_result["signature_text"]
            )
            _set_persisted_and_widget("ver_n", "_widget_ver_n", int(sig_n))
            _set_persisted_and_widget(
                "ver_reference_text", "_widget_ver_reference_text", source_text
            )
            _set_persisted_and_widget(
                "ver_user_text", "_widget_ver_user_text", source_text
            )
            st.session_state["ver_output"] = None

sig_output = st.session_state.get("sig_output")
if sig_output is not None:
    st.success(
        f"Digital Signature SHA-256 berhasil dibuat ({len(sig_output['signature_blocks'])} blok signature)!"
    )
    with st.container(border=True):
        st.markdown('<span class="nb-mint-badge">🔐 HASH SHA-256 ASLI (64 HEX)</span>', unsafe_allow_html=True)
        st.code(sig_output["sha256_hex"], language=None)

        st.markdown('<span class="nb-lavender-badge">✍️ DIGITAL SIGNATURE RSA</span>', unsafe_allow_html=True)
        st.caption("Deretan blok tanda tangan digital $S_i = (\\text{ASCII}(H_i))^d \\bmod n$:")
        st.code(sig_output["signature_text"], language=None)

    with st.expander("🔍 Lihat Rincian Proses Signing per Karakter Hash SHA-256"):
        render_styled_table(sig_output["details"])

st.divider()

# --- Bagian 2: Verifikasi Digital Signature & Deteksi Perubahan Kata ---
render_section_title("2. Verifikasi Signature & Deteksi Perubahan Kata")

with st.container(border=True):
    ver_user_text = st.text_area(
        "Masukkan Kata / Pesan yang Akan Diverifikasi",
        value=st.session_state["ver_user_text"],
        placeholder="Masukkan kata atau kalimat untuk dicek keasliannya (coba ubah 1 kata untuk melihat deteksi perubahan)...",
        height=110,
        key="_widget_ver_user_text",
        on_change=sync_widget_to_state,
        args=("_widget_ver_user_text", "ver_user_text"),
    )
    st.session_state["ver_user_text"] = ver_user_text

    ver_signature = st.text_area(
        "Digital Signature RSA",
        value=st.session_state["ver_signature"],
        placeholder="Tempel 64 blok angka Digital Signature dipisahkan spasi atau koma...",
        height=110,
        key="_widget_ver_signature",
        on_change=sync_widget_to_state,
        args=("_widget_ver_signature", "ver_signature"),
    )
    st.session_state["ver_signature"] = ver_signature

    col_ve, col_vn = st.columns(2)
    with col_ve:
        ver_e = st.number_input(
            "Eksponen Publik (e)",
            min_value=2,
            value=st.session_state["ver_e"],
            step=1,
            format="%d",
            key="_widget_ver_e",
            on_change=sync_widget_to_state,
            args=("_widget_ver_e", "ver_e", int),
            help="Masukkan nilai eksponen publik e dari Public Key (e, n).",
        )
        st.session_state["ver_e"] = int(ver_e)

    with col_vn:
        ver_n = st.number_input(
            "Modulus (n)",
            min_value=2,
            value=st.session_state["ver_n"],
            step=1,
            format="%d",
            key="_widget_ver_n",
            on_change=sync_widget_to_state,
            args=("_widget_ver_n", "ver_n", int),
            help="Masukkan nilai modulus n dari Public Key (e, n).",
        )
        st.session_state["ver_n"] = int(ver_n)

    with st.expander("📝 Pesan Asli Pembanding (Opsional — untuk menyoroti kata yang berubah)"):
        st.caption(
            "Otomatis terisi saat Anda membuat signature di Bagian 1. "
            "Jika kosong, sistem tetap memverifikasi integritas lewat hash SHA-256."
        )
        ver_ref_text = st.text_area(
            "Pesan Asli Pembanding",
            value=st.session_state["ver_reference_text"],
            placeholder="Opsional: masukkan teks asli sebelum diubah untuk melihat perbandingan kata per kata.",
            height=90,
            key="_widget_ver_reference_text",
            on_change=sync_widget_to_state,
            args=("_widget_ver_reference_text", "ver_reference_text"),
        )
        st.session_state["ver_reference_text"] = ver_ref_text

    verify_clicked = st.button("✅ Verifikasi Digital Signature", type="primary")

if verify_clicked:
    try:
        sig_blocks = parse_ciphertext(ver_signature)
        ver_res = verify_signature_sha256(
            ver_user_text, sig_blocks, int(ver_e), int(ver_n)
        )
    except ValueError as exc:
        st.session_state["ver_output"] = None
        st.error(str(exc))
    else:
        word_diff = (
            detect_word_changes(ver_ref_text, ver_user_text)
            if ver_ref_text
            else None
        )
        st.session_state["ver_output"] = {
            "verification": ver_res,
            "word_diff": word_diff,
            "checked_text": ver_user_text,
            "reference_text": ver_ref_text,
        }

ver_output = st.session_state.get("ver_output")
if ver_output is not None:
    ver_res = ver_output["verification"]
    word_diff = ver_output["word_diff"]

    if ver_res["is_valid"]:
        st.success(
            "✅ **DIGITAL SIGNATURE VALID!** Hash SHA-256 dari kata input cocok dengan tanda tangan digital. "
            "Pesan terjamin asli dan tidak mengalami perubahan kata."
        )
    else:
        st.error(
            "❌ **DIGITAL SIGNATURE TIDAK VALID!** Hash SHA-256 tidak cocok — terdeteksi adanya "
            "perubahan kata pada pesan, atau Digital Signature / Public Key $(e, n)$ tidak sesuai."
        )

    # Ringkasan perbandingan Hash SHA-256
    with st.container(border=True):
        st.markdown('<span class="nb-lavender-badge">🔎 PERBANDINGAN HASH SHA-256</span>', unsafe_allow_html=True)
        m1, m2, m3 = st.columns(3)
        m1.metric("Status Verifikasi", "VALID" if ver_res["is_valid"] else "TIDAK VALID")
        m2.metric("Blok Signature", f"{len(ver_res['details'])} / 64")
        m3.metric(
            "Perbedaan Karakter Hash",
            f"{ver_res['diff_count']} / {ver_res['max_len']} ({ver_res['diff_percentage']:.1f}%)",
        )

        st.markdown("**1. Hash SHA-256 dari Kata Input User:**")
        st.markdown(
            _render_hash_comparison_html(ver_res["actual_hash"], ver_res["recovered_hash"]),
            unsafe_allow_html=True,
        )

        st.markdown("**2. Hash SHA-256 Hasil Verifikasi Signature ($S^e \\bmod n$):**")
        st.markdown(
            _render_hash_comparison_html(ver_res["recovered_hash"], ver_res["actual_hash"]),
            unsafe_allow_html=True,
        )

        if not ver_res["is_valid"]:
            st.caption(
                "Sorotan merah menunjukkan posisi karakter hex SHA-256 yang berbeda "
                "(Avalanche Effect: perubahan kecil pada kata mengubah hampir seluruh hash)."
            )

    # Analisis Perubahan Kata
    with st.container(border=True):
        st.markdown('<span class="nb-mint-badge">📝 DETEKSI PERUBAHAN KATA</span>', unsafe_allow_html=True)

        if word_diff is None:
            if ver_res["is_valid"]:
                st.info("Tidak ada perubahan kata yang terdeteksi (verifikasi SHA-256 valid).")
            else:
                st.warning(
                    "Hash SHA-256 menyatakan isi pesan **telah berubah** atau signature tidak cocok. "
                    "Isi kolom **Pesan Asli Pembanding** di atas jika ingin melihat kata mana saja yang berubah."
                )
        else:
            if not word_diff["has_exact_changes"]:
                if ver_res["is_valid"]:
                    st.info("Kata-kata pada input user sama persis dengan pesan asli (tidak ada perubahan).")
                else:
                    st.warning(
                        "Teks input sama persis dengan pesan pembanding, tetapi **Digital Signature** atau "
                        "**Public Key (e, n)** tidak cocok."
                    )
            elif word_diff["whitespace_only_change"]:
                st.warning(
                    "⚠️ Kata-kata sama, tetapi terdapat **perubahan spasi / baris baru (whitespace)** "
                    "yang menyebabkan hash SHA-256 berubah!"
                )
            else:
                counts = word_diff["counts"]
                st.markdown(
                    f"Terdeteksi perubahan kata — **Diubah:** `{counts['replaced']}` • "
                    f"**Ditambahkan:** `{counts['inserted']}` • "
                    f"**Dihapus:** `{counts['deleted']}` • "
                    f"**Tetap:** `{counts['unchanged']}`"
                )
                st.markdown(
                    _render_word_diff_html(word_diff["tokens"]),
                    unsafe_allow_html=True,
                )
                if word_diff["changed_items"]:
                    st.markdown("#### 📋 Daftar Kata yang Berubah")
                    render_styled_table(word_diff["changed_items"])

    with st.expander("🔍 Lihat Rincian Verifikasi per Karakter Hash (M = Sᵉ mod n)"):
        render_styled_table(ver_res["details"])
elif not verify_clicked:
    st.info(
        "Masukkan kata/pesan, Digital Signature, dan Public Key $(e, n)$ di atas lalu klik "
        "**Verifikasi Digital Signature**."
    )
