# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import pandas as pd
# import joblib

# app = Flask(__name__)
# CORS(app)

# # Load the irrigation model
# model = joblib.load('FINAL_IRRIG3.pkl')  # Replace with your model file

# # Load the LabelEncoder
# label_encoder = joblib.load('FINAL_LABEL2.pkl')  # Replace with your LabelEncoder file

# # Define the feature names in the same order as the training data
# feature_names = ['crop', 'moisture', 'temp']  # Replace with your actual feature names

# @app.route('/predict', methods=['POST'])
# def predict():
#     # Get input data from the request
#     input_data = request.json
#     print("Input Data:", input_data)  # Debugging: Print input data

#     # Convert input data to a DataFrame with the correct feature names and order
#     df = pd.DataFrame([input_data], columns=feature_names)

#     # Label encode CropType using the saved LabelEncoder
#     df['crop'] ="cotton"
#     df['crop'] = label_encoder.transform(df['crop'])

#     # Debugging: Print the DataFrame and its shape
#     print("DataFrame:", df)
#     print("DataFrame Shape:", df.shape)

#     # Make prediction
#     prediction = model.predict(df)

#     # Return the prediction as JSON
#     return jsonify({"irrigation": int(prediction[0])})

# if __name__ == '__main__':
#     app.run(port=5000, debug=True)


from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib

app = Flask(__name__)
CORS(app)

# Load the irrigation model
model = joblib.load('FINAL_IRRIG3.pkl')  # Replace with your model file

# Load the LabelEncoder
label_encoder = joblib.load('FINAL_LABEL2.pkl')  # Replace with your LabelEncoder file

@app.route('/predict', methods=['POST'])
def predict():
    # Get input data from the request
    input_data = request.json
    print("Input Data:", input_data)  # Debugging: Print input data

    # Extract nested values for 'moisture' and 'temp'
    moisture_value = input_data['moisture']['moisture'] if isinstance(input_data['moisture'], dict) else input_data['moisture']
    temp_value = input_data['temp']['temp'] if isinstance(input_data['temp'], dict) else input_data['temp']

    # Default crop value to "cotton" if not provided
    crop_value = input_data.get('crop', 'cotton')

    # Create the input DataFrame
    df = pd.DataFrame({
        'crop': [crop_value],  # Use the provided crop or default to "cotton"
        'moisture': [moisture_value],
        'temp': [temp_value]
    })

    # Label encode CropType using the saved LabelEncoder
    df['crop'] = label_encoder.transform(df['crop'])

    # Debugging: Print the DataFrame and its shape
    print("DataFrame:", df)
    print("DataFrame Shape:", df.shape)

    # Make prediction
    prediction = model.predict(df)

    # Return the prediction as JSON
    return jsonify({"pump": int(prediction[0])})

if __name__ == '__main__':
    app.run(port=5000, debug=True)