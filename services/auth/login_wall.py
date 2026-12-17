import streamlit as st
from services.persistence.exercise_repository import get_or_create_user, init_db


def render_login_wall():
  init_db()

  if st.session_state.get("user_id") is not None:
    return True

  st.title("💪 AI Real-Time GYM Trainer")
  st.markdown("### Welcome! Please enter a username to start.")

  with st.form("login_form", clear_on_submit=False):
    username = st.text_input(
        "Name (unique)", placeholder="Unique name e.g. Aman Singh"
    )
    submit_button = st.form_submit_button(
        "Start Session", use_container_width=True
    )

    if submit_button:
      clean_username = username.strip()
      if not clean_username:
        st.error("Name cannot be empty.")
        return False

      user = get_or_create_user(clean_username)

      st.session_state["user_id"] = user["id"]
      st.session_state["username"] = user["username"]
      st.rerun()

  return False
