import streamlit as st
import pandas as pd
import numpy as np

st.title("hello, streamlit !")
st.write(":streamlit: This is your first streamlit ")
st.text("lets get started")
# name = st.text_input("Enter your name")
# if st.button("Greet"):
#     st.success(f"Hello, {name}!")
# df = pd.DataFrame(np.random.randn(10,2), columns =['A', 'B'])
# st.line_chart(df) 
# st.bar_chart(df)
# st.sidebar.title("Navigation")
# st.image("https://via.placeholder.com/300", caption = "Sample Image")
# st.video("https://youtu.be/d4yCWBGFCEs?si=Z0UyFBfOJS9wgFsE")
# upload_file = st.file_uploader("upload a csv", type='csv')
# if upload_file:
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)

# st.text_input("what is your name?")
# st.text_area("write something... ")
# st.number_input("pick a number", min_value=0, max_value=100)
# st.slider("choose a range ",0, 100)
# st.selectbox("select a fruit ",["apple", "banana", "mango"])
# st.multiselect("choose toppings",["cheese","tomato","olives"])
# st.radio("pick one", ["option a", "option b"])
# st.checkbox("i agree to the terms")

# if st.button("click me"):
#     st.success("button clicked!")

# if st.checkbox("show details"):
#     st.info("here are more details...")

with st.form("login_form"):
    username = st.text_input("username")
    password = st.text_input("password", type = "password")
    submitted = st.form_submit_button("login")

    if submitted:
        st.success(f"welcome, {username}!")