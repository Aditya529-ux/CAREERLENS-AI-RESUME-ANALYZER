"""CareerLens — Main Streamlit Application Entrypoint."""

from __future__ import annotations

import streamlit as st

from config import APP_NAME, ASSETS_DIR
from ui.pages.dashboard import render_dashboard_page
from ui.pages.overview import render_overview_page
from ui.pages.report import render_report_page
from ui.pages.settings import render_settings_page
from ui.pages.skills import render_skills_page
from ui.pages.suggestions import render_suggestions_page
from ui.pages.upload import render_upload_page
from ui.sidebar import render_sidebar
from ui.theme import inject_theme


def main() -> None:
    """Configure Streamlit page, inject CareerLens theme, and route active page."""
    favicon_path = ASSETS_DIR / "favicon.svg"
    st.set_page_config(
        page_title=f"{APP_NAME} — AI Resume Analyzer",
        page_icon=str(favicon_path) if favicon_path.exists() else "📄",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    inject_theme()

    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "upload"

    active_page = render_sidebar()

    page_router = {
        "overview": render_overview_page,
        "upload": render_upload_page,
        "dashboard": render_dashboard_page,
        "skills": render_skills_page,
        "suggestions": render_suggestions_page,
        "report": render_report_page,
        "settings": render_settings_page,
    }

    handler = page_router.get(active_page, render_upload_page)
    handler()


if __name__ == "__main__":
    main()
