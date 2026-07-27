import pickle
import json
import pandas as pd
import numpy as np
import streamlit as st

with open('model_lin_reg.pkl', 'rb') as file_1:
  model_lin_reg = pickle.load(file_1)

with open('model_scaler.pkl', 'rb') as file_2:
  model_scaler = pickle.load(file_2)

with open('model_encoder.pkl','rb') as file_3:
  model_encoder = pickle.load(file_3)

with open('list_num_cols.txt', 'r') as file_4:
  list_num_cols = json.load(file_4)

with open('list_cat_cols.txt', 'r') as file_5:
  list_cat_cols = json.load(file_5)


def run():
  
  attr_str = 'PaceTotal,ShootingTotal,PassingTotal,DribblingTotal,DefendingTotal,PhysicalityTotal'
  attrs = attr_str.split(',')
  attr_map = {}
  
  with st.form(key='form_fifa_22_rmt_57'):
    name = st.text_input('Name:', placeholder='Enter your name')
    age = st.number_input('Age (year)', value=20, min_value=17, max_value=50, help="Player's age")
    weight = st.number_input('Weight (kg)', value=60, min_value=50, max_value=100)
    height = st.slider('Height (cm)', min_value=160, value=180, max_value=200)
    price = st.number_input('Price (USD)', min_value=0, max_value=250000000, value=0)
    st.markdown('---')

    attacking_work_rate = st.selectbox('Attacking Work Rate', ('Low', 'Medium', 'High'), index=0)
    defensive_work_rate = st.radio('Defensive Work Rate', ('Low', 'Medium', 'High'), index=0)

    for attr in attrs:
      attr_map[attr] = st.number_input(attr, value=50, min_value=0, max_value=100, help=f"{attr} Rating")

    submitted = st.form_submit_button('Predict')

  data_inf = {
    'Name': name,
    'Age': age,
    'Height': height,
    'Weight': weight,
    'Price': price,
    'AttackingWorkRate': attacking_work_rate,
    'DefensiveWorkRate': defensive_work_rate,
  }
  for key, val in attr_map.items():
    data_inf[key] = val


  data_inf = pd.DataFrame([data_inf])
  st.dataframe(data_inf)

  if submitted:
    data_inf_num = data_inf[list_num_cols]
    data_inf_cat = data_inf[list_cat_cols]

    data_inf_num_scaled = model_scaler.transform(data_inf_num)

    data_inf_cat_encoded = model_encoder.transform(data_inf_cat)

    data_inf_final = np.concatenate([data_inf_num_scaled, data_inf_cat_encoded], axis=1)

    y_pred_inf = model_lin_reg.predict(data_inf_final)
    
    st.write('## Your Overall Rating: ', str(int(y_pred_inf)))



if __name__ == '__main__':
  run()