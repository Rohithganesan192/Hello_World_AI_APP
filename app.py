import streamlit as st
import numpy as np
from model import train

#Title
st.title("Hello World AI App")
st.subheader("This is a simple AI app that predicts the output based on the input using a linear regression model.")

#Train the model
model=train()

#Sidebar
st.sidebar.header("Input features")
input_value=st.sidebar.slider("Select a value for x",1,10,1)

#Prediction
input_array=np.array([[input_value]])
prediction=model.predict(input_array)

#display the prediction
st.write(f'The Input value:{input_value}')
st.write(f'The Predicted value:{prediction[0]:.2f}')