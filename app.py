import streamlit as st
import re

previous_data = st.session_state.get("previous_data", None)
data = None

with st.form("my_form"):
    st.title("Title")
    st.header("Header")
    st.subheader("Subheader")

    st.write("General text output")
    st.markdown("**Markdown supported**")

    st.divider()

    st.caption("Small caption text")

    def greet(name):
        return f"Hello {name}"

    name = st.text_input("Name")

    if name:
        st.write(greet(name))

    skills = st.multiselect(
        "Select skills",
        ["Python", "SQL", "ML", "Statistics"]
    )

    st.write("Selected skills:", skills)

    gender = st.radio(
        "Select gender",
        ["Male", "Female", "Other"]
    )
    st.write("Selected gender:", gender)

    age = st.slider(
        "Age",
        min_value=0,
        max_value=100,
        value=25
    )
    st.write("Selected age:", age)

    range_val = st.slider(
        "Select range",
        0,
        100,
        (20, 50)
    )
    st.write(f"Selected range: Min={range_val[0]}, Max={range_val[1]}")

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=120,
        step=1
    )
    st.write("Entered age:", age)

    price = st.number_input(
        "Price",
        min_value=0.0,
        step=0.01,
        format="%.2f"
    )
    st.write("Entered price:", price)


    email = st.text_input("Enter email")
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if email:
        if re.match(pattern, email):
            st.success("Valid email")
        else:
            st.error("Invalid email")

    submitted = st.form_submit_button("Submit")

if submitted:
    # display all data in dictionary format
    data = {
        "Name": name,
        "Skills": skills,
        "Gender": gender,
        "Age": age,
        "Range": range_val,
        "Price": price,
        "Email": email
    }

    st.session_state["previous_data"] = data


col1, col2 = st.columns(2)
with col1:
    st.write("Previous Data:")
    st.write(previous_data if previous_data else "No previous data")

with col2:
    st.write("Latest Data:")
    st.write(data if data else "No data submitted yet")


st.sidebar.title("Settings")
sideage = st.sidebar.slider("Age", 0, 100)
st.write("Selected side age:", sideage)