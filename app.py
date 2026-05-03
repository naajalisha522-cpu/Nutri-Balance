import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from nutrition_database import nutrition_data
from PIL import Image


model = load_model("model/nutribalance_model.h5")

class_labels = {
    0: "Bread",
    1: "Dairy",
    2: "Dessert",
    3: "Egg",
    4: "Fried Food",
    5: "Meat"
}


st.set_page_config(page_title="NutriBalance AI", page_icon="🍔", layout="centered")


st.markdown("<h1 style='text-align: center;'>🍽 NutriBalance AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Upload food image → Get nutrition instantly</p>", unsafe_allow_html=True)


uploaded_file = st.file_uploader(" Upload Food Image", type=["jpg", "png", "jpeg"])

def predict_food(img):
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)
    class_index = np.argmax(prediction)

    food = class_labels[class_index]
    nutrition = nutrition_data.get(food, {})

    return food, nutrition


if uploaded_file is not None:
    img = Image.open(uploaded_file)

    
    st.image(img, caption="Uploaded Image", use_container_width=True)

    
    if st.button("Analyze Food"):
        with st.spinner("Analyzing..."):
            food, nutrition = predict_food(img)

        st.success(f" Detected: {food}")

    
        col1, col2 = st.columns(2)

        with col1:
            st.metric(" Calories", nutrition.get("calories"))
            st.metric(" Carbs", nutrition.get("carbs"))

        with col2:
            st.metric(" Protein", nutrition.get("protein"))
            st.metric(" Fat", nutrition.get("fat"))

        st.markdown("---")
        st.info(" Values are estimated based on food category.")