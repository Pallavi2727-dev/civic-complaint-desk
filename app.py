import streamlit as st
from model import train, priority
from database import add_complaint, get_all, update_status

@st.cache_resource
def get_model():
    return train()

st.title("Civic Complaint Desk")
report, admin = st.tabs(["Report a problem", "Admin"])

with report:
    text = st.text_area("What is the problem? (in English)")
    location = st.text_input("Where is it?")
    if st.button("Send complaint"):
        if not text.strip() or not location.strip():
            st.warning("Enter both the problem and the location.")
        else:
            category = get_model().predict([text])[0]
            level = priority(text)
            new_id = add_complaint(text, location, category, level)
            st.success(f"Complaint {new_id} saved. "
                       f"Category: {category}. Priority: {level}.")

with admin:
    # demo password matrame
    if st.text_input("Admin password", type="password") == "admin123":
        df = get_all()
        if df.empty:
            st.info("No complaints yet.")
        else:
            st.dataframe(df, hide_index=True)
            cid = st.selectbox("Complaint id", df["id"])
            status = st.selectbox("New status",
                                  ["Pending", "In progress", "Resolved"])
            if st.button("Update status"):
                update_status(int(cid), status)
                st.rerun()