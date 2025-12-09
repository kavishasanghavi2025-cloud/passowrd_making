import streamlit as st

# Page title
st.title("Lecture Attendance System")

# Given data
div = "Div B"
session_taken_by = "ABC"
lecture_name = "Python"
password_by_sir = 45007

# Input from user
password_by_student = st.number_input("Enter the password", step=1)

# Button to check password
if st.button("Submit"):
    if password_by_student == password_by_sir:
        st.success("✅ Attendance given")
    else:
        st.error("❌ No attendance for you")

    # Display lecture info
    st.write("---")
    st.write("### Lecture Details")
    st.write(f"**Lecture:** {lecture_name}")
    st.write(f"**Division:** {div}")
    st.write(f"**Taken by:** {session_taken_by}")
