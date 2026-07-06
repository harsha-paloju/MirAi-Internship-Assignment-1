import streamlit as st

st.title("This is my calculator")

num1=st.number_input("Enter Any Number 1:")
num2=st.number_input("Enter your number 2:")

if st.button("Add"):
    ans=num1+num2
    st.write(f"your answer is {ans}")
    
elif st.button("subtract"):
    ans=num1-num2
    st.write(f"your answer is {ans}")
      
elif st.button("Divide"):
    ans=num1/num2
    st.write(f"your answer is {ans}")
    
elif st.button("multiply"):
    ans=num1*num2
    st.write(f"your answer is {ans}")