import streamlit as st
import time
st.title("hungerzz tiffins")
st.subheader("welcome to our website")
st.write("login")
name=st.text_input("Name")
email=st.text_input("email \ gmail")
age=st.number_input("Age",step=1)
password = st.text_input("Password",type="password")
st.button("Submit")
st.radio("MENU",["idli-$40","dosa-$60","vada-$55","bonda-$60","uttapam-$45"])
num=st.selectbox("feedback",["default","excellent","good","average","bad"])
st.radio("ratings",["😋","😐","🤮"])