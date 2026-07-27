import streamlit as st
import eda
import pred

st.set_page_config(
    page_title='FIFA 2022',
    layout='wide',
    initial_sidebar_state='expanded'
)

page = st.sidebar.selectbox('Page Select:', ('EDA', 'Prediction'))
if page == 'EDA':
    eda.run()
else:
    pred.run()