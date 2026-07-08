import streamlit as st

st.title("MirAi internship Assignment")

st.write("This is the first assignment given to us in the internship")

user_name=st.text_input("Enter your Name:")

user_message=st.text_input("Write your message:")

if st.button("Transmit"):
    if not user_name:
        st.error("Please Provide Your Name")
        
    if not user_message:
        st.warning("Please Type a message to transmit")
        
    if user_name and user_message:
        st.success("Transimission successfull!")
        st.write("We recieved your message!")
        length=len(user_message)
        tokens=length//4
        
        st.info(f"System check: Your message will consume approximately {tokens} tokens from our context window")
        
        
        
        
        
    