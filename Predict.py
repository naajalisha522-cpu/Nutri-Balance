import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from nutrition_database import nutrition_data

print(" Prediction system running...")

# Load model
model = load_model("model/nutribalance_model.h5")

# Class labels (must match training)
class_labels = {
    0: "Bread",
    1: "Dairy",
    2: "Dessert",
    3: "Egg",
    4: "Fried Food",
    5: "Meat"
}

def predict_food(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)
    class_index = np.argmax(prediction)

    food_name = class_labels[class_index]
    nutrition = nutrition_data.get(food_name, {})

    return food_name, nutrition



if __name__ == "__main__":
    img_path = input("Enter image path: ").strip().strip('"')

    food, nutrition = predict_food(img_path)

    print("\nFood Detected:", food)
    print(" Calories:", nutrition.get("calories"))
    print(" Carbs:", nutrition.get("carbs"))
    print(" Protein:", nutrition.get("protein"))
    print(" Fat:", nutrition.get("fat"))