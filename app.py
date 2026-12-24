import time

import streamlit as st

# A working day: Streamlit's own 30 days would outlast a closed account.
SESSION_SECONDS = 8 * 60 * 60

if not st.user.is_logged_in:
    st.button("Sign in", on_click=st.login)
    st.stop()

if time.time() - st.user.iat > SESSION_SECONDS:
    st.logout()
    st.stop()

# From here on, someone is signed in.
st.title(f"Hello {st.user.name}")
# Key your own users by `sub`: names and emails change.
st.json(
    {
        "sub": st.user.sub,
        "name": st.user.name,
        "email": st.user.get("email"),
        "roles": st.user.get("realm_access", {}).get("roles", []),
    }
)
st.button("Sign out", on_click=st.logout)
