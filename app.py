import streamlit as st
import pandas as pd
import pickle

st.title('Salary Prediction App')
st.image("https://rankush-vishwakarma.github.io/Portfolio/assets/images/Salary-pred.png")

#Loading model
with open('LinearRegression.pickle', 'rb') as f:
    model = pickle.load(f)


age = st.number_input('Enter your age: ',18,60)
exp = st.number_input('Enter your years of experience: ',0,30)
edu = st.selectbox('Select your education level: ', [ "Bachewilor's", "Master's", "PhD"])

if edu == "Bachelor's":
    b = 1; m = 0; p = 0

elif edu == "Master's":
    b = 0; m = 1; p = 0

else:
    b = 0; m = 0; p = 1

if st.button("Submit"):
    # Age    Years of Experience    Bachelor's    Master's    PhD    
    df = pd.DataFrame(
        {'Age': [age], 
         'Years of Experience': [exp],
         "Bachelor's": [b],
         "Master's": [m], 
         "PhD": [p]}
    )
    result = model.predict(df)[0]
    st.dataframe(df)
    st.write(result)
