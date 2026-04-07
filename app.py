import streamlit as st

st.title("🎓 Student Marks Calculator")

name = st.text_input("Enter your name")

m1 = st.number_input("Enter marks for Subject 1")
m2 = st.number_input("Enter marks for Subject 2")
m3 = st.number_input("Enter marks for Subject 3")

if st.button("Calculate"):
    total = m1 + m2 + m3
    average = total / 3

    st.success(f"Student: {name}")
    st.write(f"Total Marks: {total}")
    st.write(f"Average: {average}")

    if average >= 75:
        st.write("Grade: A")
    elif average >= 50:
        st.write("Grade: B")
    else:
        st.write("Grade: C")
