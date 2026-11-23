from __future__ import annotations

import base64
import difflib
import hashlib
import math
from typing import Any

try:
    from sympy import isprime as _sympy_isprime, mod_inverse as _sympy_mod_inverse

    HAS_SYMPY = True
except ImportError:
    _sympy_isprime = None
    _sympy_mod_inverse = None
    HAS_SYMPY = False


def is_prime(number: int) -> bool:
    """Memeriksa apakah suatu bilangan bulat merupakan bilangan prima."""
    if not isinstance(number, int) or isinstance(number, bool):
        return False
    if _sympy_isprime is not None:
        return bool(_sympy_isprime(number))

    if number < 2:
        return False
    if number in (2, 3):
        return True
    if number % 2 == 0 or number % 3 == 0:
        return False
    divisor = 5
    while divisor * divisor <= number:
        if number % divisor == 0 or number % (divisor + 2) == 0:
            return False
        divisor += 6
    return True


def mod_inverse(e: int, phi_n: int) -> int:
    """Menghitung modular inverse d sehingga (d * e) % phi_n == 1."""
    if _sympy_mod_inverse is not None:
        return int(_sympy_mod_inverse(e, phi_n))
    return pow(e, -1, phi_n)


def validate_rsa_parameters(p: int, q: int, e: int) -> tuple[bool, list[str]]:
    """Memvalidasi parameter prima (p, q) dan eksponen publik (e) untuk RSA."""
    errors: list[str] = []

    p_valid = is_prime(p)
    q_valid = is_prime(q)

    if not p_valid:
        errors.append(f"Nilai **p = {p}** bukan bilangan prima.")
    if not q_valid:
        errors.append(f"Nilai **q = {q}** bukan bilangan prima.")
    if p_valid and q_valid and p == q:
        errors.append(
            f"Nilai **p** dan **q** tidak boleh sama ({p} = {q}). "
            "Pilih dua bilangan prima yang berbeda."
        )

    if p_valid and q_valid and p != q:
        phi_n = (p - 1) * (q - 1)
        if phi_n <= 2:
            errors.append(
                f"Nilai φ(n) = ({p} - 1) × ({q} - 1) = {phi_n} terlalu kecil, "
                "sehingga tidak ada nilai e yang memenuhi syarat 1 < e < φ(n)."
            )
        else:
            if not (1 < e < phi_n):
                errors.append(
                    f"Nilai **e = {e}** tidak memenuhi syarat **1 < e < φ(n)** "
                    f"(1 < e < {phi_n})."
                )
            elif math.gcd(e, phi_n) != 1:
                errors.append(
                    f"Nilai **gcd(e, φ(n)) = gcd({e}, {phi_n}) = {math.gcd(e, phi_n)} ≠ 1**. "
                    "Eksponen publik e harus relatif prima terhadap φ(n)."
                )

    return len(errors) == 0, errors


def suggest_valid_e(phi_n: int, limit: int = 8) -> list[int]:
    """Mengembalikan beberapa kandidat eksponen publik e yang valid untuk phi_n."""
    if phi_n <= 2:
        return []

    candidates: list[int] = []
    preferred = [3, 5, 17, 257, 65537]
    for val in preferred:
        if 1 < val < phi_n and math.gcd(val, phi_n) == 1:
            candidates.append(val)
            if len(candidates) >= limit:
                return candidates

    val = 3
    while val < phi_n and len(candidates) < limit:
        if val not in candidates and math.gcd(val, phi_n) == 1:
            candidates.append(val)
        val += 2
    return candidates


def generate_keys(p: int, q: int, e: int) -> dict[str, Any]:
    """Menghitung parameter kunci RSA (n, phi_n, d, public_key, private_key)."""
    is_valid, errors = validate_rsa_parameters(p, q, e)
    if not is_valid:
        raise ValueError(" ".join(errors))

    n = p * q
    phi_n = (p - 1) * (q - 1)
    d = mod_inverse(e, phi_n)

    return {
        "p": p,
        "q": q,
        "n": n,
        "phi_n": phi_n,
        "e": e,
        "d": d,
        "public_key": (e, n),
        "private_key": (d, n),
    }


def _display_char(char: str) -> str:
    """Mengubah karakter kontrol/whitespace menjadi label yang mudah dibaca di tabel."""
    special = {
        " ": "[spasi]",
        "\n": "[newline]",
        "\r": "[CR]",
        "\t": "[tab]",
    }
    if char in special:
        return special[char]
    if not char.isprintable():
        return f"[U+{ord(char):04X}]"
    return char


def encrypt_text(plaintext: str, e: int, n: int) -> tuple[list[int], list[dict[str, Any]]]:
    """Mengenkripsi teks plaintext per karakter menggunakan kunci publik (e, n)."""
    if not plaintext:
        raise ValueError("Plaintext tidak boleh kosong.")
    if n <= 1:
        raise ValueError("Nilai modulus n harus lebih besar dari 1.")

    invalid_chars = [
        (ch, ord(ch)) for ch in plaintext if ord(ch) >= n
    ]
    if invalid_chars:
        sample_char, sample_code = invalid_chars[0]
        raise ValueError(
            f"Nilai modulus n = {n} terlalu kecil untuk mengenkripsi karakter "
            f"'{_display_char(sample_char)}' (kode ASCII/Unicode = {sample_code}). "
            f"Syarat RSA mengharuskan setiap nilai numerik karakter M < n. "
            "Gunakan pasangan bilangan prima p dan q yang lebih besar "
            "(disarankan n > 127 untuk karakter ASCII standar)."
        )

    ciphertext_blocks: list[int] = []
    details: list[dict[str, Any]] = []

    for idx, ch in enumerate(plaintext, start=1):
        m = ord(ch)
        c = pow(m, e, n)
        ciphertext_blocks.append(c)
        details.append(
            {
                "No": idx,
                "Karakter": _display_char(ch),
                "Kode ASCII (M)": m,
                "Perhitungan": f"{m}^{e} mod {n}",
                "Ciphertext Blok (C)": c,
            }
        )

    return ciphertext_blocks, details


def format_ciphertext(blocks: list[int]) -> dict[str, str]:
    """Menyusun hasil ciphertext ke beberapa format representasi yang rapi."""
    space_joined = " ".join(str(c) for c in blocks)
    comma_joined = ", ".join(str(c) for c in blocks)
    hex_joined = " ".join(f"{c:X}" for c in blocks)
    base64_encoded = base64.b64encode(space_joined.encode("utf-8")).decode("ascii")

    return {
        "space": space_joined,
        "comma": comma_joined,
        "hex": hex_joined,
        "base64": base64_encoded,
    }


def parse_ciphertext(raw_text: str) -> list[int]:
    """Mem-parsing input teks ciphertext (dipisahkan spasi atau koma) menjadi daftar integer."""
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Ciphertext tidak boleh kosong.")

    normalized = cleaned.replace(",", " ")
    tokens = normalized.split()
    if not tokens:
        raise ValueError("Ciphertext tidak mengandung blok angka yang valid.")

    blocks: list[int] = []
    for idx, token in enumerate(tokens, start=1):
        if not token.isdigit():
            raise ValueError(
                f"Format ciphertext tidak valid pada blok ke-{idx} ('{token}'). "
                "Masukkan hanya bilangan bulat non-negatif yang dipisahkan spasi atau koma."
            )
        blocks.append(int(token))

    return blocks


def decrypt_blocks(
    blocks: list[int], d: int, n: int
) -> tuple[str, list[dict[str, Any]]]:
    """Mendekripsi daftar blok ciphertext integer menggunakan kunci privat (d, n)."""
    if not blocks:
        raise ValueError("Daftar blok ciphertext tidak boleh kosong.")
    if d < 1:
        raise ValueError("Nilai eksponen privat d harus bilangan bulat ≥ 1.")
    if n < 2:
        raise ValueError("Nilai modulus n harus bilangan bulat ≥ 2.")

    invalid_blocks = [(idx, c) for idx, c in enumerate(blocks, start=1) if c < 0 or c >= n]
    if invalid_blocks:
        idx, c = invalid_blocks[0]
        raise ValueError(
            f"Blok ciphertext ke-{idx} bernilai C = {c}, yang tidak valid untuk modulus n = {n} "
            "(setiap blok ciphertext harus memenuhi 0 ≤ C < n)."
        )

    decoded_chars: list[str] = []
    details: list[dict[str, Any]] = []

    for idx, c in enumerate(blocks, start=1):
        m = pow(c, d, n)
        if m > 0x10FFFF or (0xD800 <= m <= 0xDFFF):
            raise ValueError(
                f"Hasil dekripsi blok ke-{idx} (C = {c}) menghasilkan nilai numerik M = {m} "
                "yang bukan kode karakter Unicode valid. Periksa kembali nilai d, n, atau ciphertext Anda."
            )
        ch = chr(m)
        decoded_chars.append(ch)
        details.append(
            {
                "No": idx,
                "Ciphertext Blok (C)": c,
                "Perhitungan": f"{c}^{d} mod {n}",
                "Kode ASCII/Numerik (M)": m,
                "Karakter": _display_char(ch),
            }
        )

    return "".join(decoded_chars), details


def compute_sha256(text: str) -> str:
    """Menghitung digest heksadesimal SHA-256 (64 karakter) dari teks UTF-8."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sign_message_sha256(message: str, d: int, n: int) -> dict[str, Any]:
    """Menandatangani hash SHA-256 pesan per karakter hex menggunakan Private Key (d, n)."""
    if not message:
        raise ValueError("Pesan asli tidak boleh kosong.")
    if d < 1:
        raise ValueError("Nilai eksponen privat d harus bilangan bulat ≥ 1.")
    if n <= 102:
        raise ValueError(
            f"Nilai modulus n = {n} terlalu kecil untuk menandatangani karakter hex SHA-256 "
            "(kode ASCII maksimal 'f' adalah 102). Gunakan modulus n > 102."
        )

    sha256_hex = compute_sha256(message)
    signature_blocks: list[int] = []
    details: list[dict[str, Any]] = []

    for idx, ch in enumerate(sha256_hex, start=1):
        m = ord(ch)
        s = pow(m, d, n)
        signature_blocks.append(s)
        details.append(
            {
                "No": idx,
                "Karakter Hash": ch,
                "Kode ASCII (M)": m,
                "Perhitungan (M^d mod n)": f"{m}^{d} mod {n}",
                "Blok Signature (S)": s,
            }
        )

    return {
        "message": message,
        "sha256_hex": sha256_hex,
        "signature_blocks": signature_blocks,
        "signature_text": " ".join(str(s) for s in signature_blocks),
        "details": details,
    }


def verify_signature_sha256(
    message: str, signature_blocks: list[int], e: int, n: int
) -> dict[str, Any]:
    """Memverifikasi Digital Signature RSA terhadap hash SHA-256 dari pesan input."""
    if not message:
        raise ValueError("Kata / pesan yang akan diverifikasi tidak boleh kosong.")
    if not signature_blocks:
        raise ValueError("Blok Digital Signature tidak boleh kosong.")
    if e < 2:
        raise ValueError("Nilai eksponen publik e harus bilangan bulat ≥ 2.")
    if n < 2:
        raise ValueError("Nilai modulus n harus bilangan bulat ≥ 2.")

    invalid_blocks = [
        (idx, s) for idx, s in enumerate(signature_blocks, start=1) if s < 0 or s >= n
    ]
    if invalid_blocks:
        idx, s = invalid_blocks[0]
        raise ValueError(
            f"Blok signature ke-{idx} bernilai S = {s}, tidak valid untuk modulus n = {n} "
            "(setiap blok harus memenuhi 0 ≤ S < n)."
        )

    actual_hash = compute_sha256(message)
    recovered_chars: list[str] = []
    recovered_codes: list[int] = []
    details: list[dict[str, Any]] = []

    for idx, s in enumerate(signature_blocks, start=1):
        m = pow(s, e, n)
        recovered_codes.append(m)
        rec_char = chr(m) if 32 <= m <= 126 else f"[{m}]"
        recovered_chars.append(rec_char)

        expected_char = actual_hash[idx - 1] if idx <= len(actual_hash) else "-"
        is_char_match = (m < 127) and (chr(m) == expected_char)
        details.append(
            {
                "No": idx,
                "Blok Signature (S)": s,
                "Perhitungan (S^e mod n)": f"{s}^{e} mod {n}",
                "Nilai Pulih (M)": m,
                "Hash Signature": rec_char,
                "Hash Input User": expected_char,
                "Status": "Cocok" if is_char_match else "Berbeda",
            }
        )

    all_hex_chars = all(
        code < 127 and chr(code) in "0123456789abcdef" for code in recovered_codes
    )
    recovered_hash = (
        "".join(chr(code) for code in recovered_codes)
        if all_hex_chars
        else "".join(recovered_chars)
    )
    signature_length_ok = len(signature_blocks) == len(actual_hash)
    is_valid = signature_length_ok and all_hex_chars and (recovered_hash == actual_hash)

    max_len = max(len(actual_hash), len(recovered_codes))
    diff_count = 0
    for idx in range(max_len):
        act_c = actual_hash[idx] if idx < len(actual_hash) else None
        rec_c = (
            chr(recovered_codes[idx])
            if idx < len(recovered_codes) and recovered_codes[idx] < 127
            else None
        )
        if act_c is None or rec_c is None or act_c != rec_c:
            diff_count += 1

    diff_percentage = (diff_count / max_len * 100.0) if max_len else 0.0

    return {
        "is_valid": is_valid,
        "actual_hash": actual_hash,
        "recovered_hash": recovered_hash,
        "all_hex_chars": all_hex_chars,
        "signature_length_ok": signature_length_ok,
        "diff_count": diff_count,
        "max_len": max_len,
        "diff_percentage": diff_percentage,
        "details": details,
    }


def detect_word_changes(original_text: str, current_text: str) -> dict[str, Any]:
    """Membandingkan teks asli dengan teks input user untuk mendeteksi perubahan kata."""
    orig_words = original_text.split()
    curr_words = current_text.split()
    matcher = difflib.SequenceMatcher(None, orig_words, curr_words)

    tokens: list[tuple[str, str]] = []
    changed_items: list[dict[str, Any]] = []
    counts = {"unchanged": 0, "replaced": 0, "deleted": 0, "inserted": 0}

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        orig_slice = " ".join(orig_words[i1:i2])
        curr_slice = " ".join(curr_words[j1:j2])

        if tag == "equal":
            counts["unchanged"] += i2 - i1
            tokens.append(("equal", curr_slice))
        elif tag == "replace":
            counts["replaced"] += max(i2 - i1, j2 - j1)
            tokens.append(("delete", orig_slice))
            tokens.append(("insert", curr_slice))
            changed_items.append(
                {
                    "Posisi Kata": f"#{i1 + 1}" if i2 - i1 == 1 else f"#{i1 + 1}–{i2}",
                    "Jenis Perubahan": "Kata Diubah",
                    "Kata Asli": orig_slice,
                    "Kata Input User": curr_slice,
                }
            )
        elif tag == "delete":
            counts["deleted"] += i2 - i1
            tokens.append(("delete", orig_slice))
            changed_items.append(
                {
                    "Posisi Kata": f"#{i1 + 1}" if i2 - i1 == 1 else f"#{i1 + 1}–{i2}",
                    "Jenis Perubahan": "Kata Dihapus",
                    "Kata Asli": orig_slice,
                    "Kata Input User": "(dihapus)",
                }
            )
        elif tag == "insert":
            counts["inserted"] += j2 - j1
            tokens.append(("insert", curr_slice))
            changed_items.append(
                {
                    "Posisi Kata": f"#{j1 + 1}" if j2 - j1 == 1 else f"#{j1 + 1}–{j2}",
                    "Jenis Perubahan": "Kata Ditambahkan",
                    "Kata Asli": "(tidak ada)",
                    "Kata Input User": curr_slice,
                }
            )

    whitespace_only_change = (original_text != current_text) and (not changed_items)

    return {
        "has_exact_changes": original_text != current_text,
        "whitespace_only_change": whitespace_only_change,
        "tokens": tokens,
        "changed_items": changed_items,
        "counts": counts,
    }
