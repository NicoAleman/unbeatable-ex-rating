"""Other Tools page for the Streamlit app."""

import importlib

import streamlit as st

import keybind_configurator_ui as keybind_configurator_ui_module
import rating.keybind_configurator as keybind_configurator_module

importlib.reload(keybind_configurator_module)
importlib.reload(keybind_configurator_ui_module)

from keybind_configurator_ui import render_keybind_configurator


def render_other_tools_page() -> None:
    if "selected_tool" not in st.session_state:
        st.session_state.selected_tool = "keybind_configurator"

    selected_tool = st.session_state.selected_tool
    if selected_tool == "keybind_configurator":
        render_keybind_configurator()
    elif selected_tool == "bingo":
        import bingo_board_ui as bingo_board_ui_module
        import rating.bingo as bingo_module

        importlib.reload(bingo_module)
        importlib.reload(bingo_board_ui_module)
        from bingo_board_ui import render_bingo_board

        render_bingo_board()
    else:
        st.warning("That tool is not available yet.")
