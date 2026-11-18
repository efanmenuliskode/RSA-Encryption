from __future__ import annotations

from typing import Any, Callable

import streamlit as st


def init_persisted_state(defaults: dict[str, Any]) -> None:
    """Menginisialisasi key session_state non-widget agar tetap tersimpan saat pindah halaman."""
    for key, default_value in defaults.items():
        st.session_state.setdefault(key, default_value)


def sync_widget_to_state(
    widget_key: str,
    state_key: str,
    transform: Callable[[Any], Any] | None = None,
) -> None:
    """Menyalin nilai widget ke key session_state permanen setiap kali nilai berubah."""
    value = st.session_state[widget_key]
    st.session_state[state_key] = transform(value) if transform is not None else value
