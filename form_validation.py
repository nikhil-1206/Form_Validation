import streamlit as st
import re

st.markdown("Form Validation Project")

name = st.text_input("Enter Your Name")
name_valid = re.fullmatch(r"[a-zA-Z][a-zA-Z]*" ,name)

DOB = st.text_input("Enter DOB(mm-dd-yyyy)")
DOB_valid = re.fullmatch(r"\b[0-9]{2}-[0-9]{2}-[0-9]{4}\b" ,DOB)

Email = st.text_input("Enter Valid  emailID")
Email_valid = re.fullmatch(r"\b[a-zA-Z][a-zA-Z0-9]*@[a-zA-Z]+.[a-z]{2,3}\b" ,Email)

Phone_NO = st.text_input("Enter the 10-digit mobile number")
Phone_NO_valid = re.fullmatch(r"\b[0-9]{10}\b" ,Phone_NO)

if st.button("SUBMIT"):
    if name_valid and DOB_valid and Email_valid and Phone_NO_valid:
        st.success("All the data is valid")
        st.markdown(f"NAME: {name}")
        st.markdown(f"DOB: {DOB}")
        st.markdown(f"Email: {Email}")
        st.markdown(f"Mobile_Number: {Phone_NO}")
    else :
        st.error("Data is Invalid")

    if not name_valid:
        st.warning("Invalid Name Format")

    if not DOB_valid:
        st.warning("Invalid DOB Format")

    if not Email_valid:
        st.warning("Invalid Email Format")

    if not Phone_NO_valid:
        st.warning("Invalid Mobile Number Format")