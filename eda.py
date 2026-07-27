import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.image as mpimage
import plotly.express as px

def run():
    st.title('FIFA 2022 Player Rating Predictor')
    st.subheader('This page contains Exploratory Data Analysis on FIFA 2022 dataset')

    st.image('https://hybrid.co.id/wp-content/uploads/2022/02/286002f850374c51cc10f6924e40a1dd_FIFA-22.jpeg', caption='EA FIFA 2022')

    
    df = pd.read_csv('https://raw.githubusercontent.com/FTDS-learning-materials/phase-1/refs/heads/v2.3/w1/P1W1D1PM%20-%20Machine%20Learning%20Problem%20Framing.csv')
    st.write('# The Dataset')
    st.dataframe(df)

    cat_cols = ['Name', 'AttackingWorkRate', 'DefensiveWorkRate']
    df_num = df.drop(columns=[*cat_cols, 'Name'])

    st.write('# Data Distribution')
    selected_col = st.selectbox('Select column', list(df_num.columns))
    dist_fig = plt.figure(figsize=(15,5))
    sns.histplot(df[selected_col], bins=30, kde=True)
    st.pyplot(dist_fig)

    st.write('# Data Plot')
    x_col = st.selectbox('Select x column', list(df_num.columns), key='x_col')
    y_col = st.selectbox('Select y column', list(df_num.columns), key='y_col')
    sct_fig = px.scatter(df, x=x_col, y=y_col, hover_data=['Name'])
    st.plotly_chart(sct_fig)


    st.write('Sponsored by:')
    st.image('https://www.hacktiv8.com/_next/image?url=%2Flogo.png&w=3840&q=75', width=200)


if __name__ == '__main__':
    run()