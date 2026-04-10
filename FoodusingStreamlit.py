import google.generativeai as genai
import streamlit as st
from PIL import Image
genai.configure(api_key="AIzaSyC8XK2ngJhptPwZPKtdOy1xjuBt2nnwJ8M")
model=genai.GenerativeModel("gemini-2.5-flash")  
st.title("Image Q/A with Gemini")
a = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png", "AVIF"])
prompt =st.text_input("Enter your question about the image:")
b = "You are an Food expert. you should provide the How much carbohydrates, proteins, fats, vitamins, Nutrients present in the food item.If user asks other than this answer I do not have answer for this query."
if st.button('submit'):
    img=Image.open(a)
    response  = model.generate_content([img, prompt ,b])
    st.write(response.text)