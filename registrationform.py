import streamlit as st
import time
st.title("REGISTRATION FORM")
st.write("DETAILS")
name=st.text_input("first Name")
name=st.text_input("last Name")
name=st.text_input("ph.no")
email=st.text_input("email \ gmail")
age=st.number_input("Age",step=1)
password = st.text_input("Password",type="password")
st.radio("Gender",["male","female","other"])
num=st.selectbox("nation",["India","america","africa","russia","other"])
text=st.text_area("address")
st.checkbox("I agree terms and conditions")
st.button("Submit")
st.balloons()


