from flask import Flask, render_template, request
import pickle

# Step 1: Load the trained model and vectorizer
with open('model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

with open('vectorizer.pkl', 'rb') as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)

# Step 2: Create Flask app
app = Flask(__name__)

# Step 3: Define home page
@app.route('/')
def home():
    return render_template('index.html')

# Step 4: Predict route
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        message = request.form['message']
        message_vector = vectorizer.transform([message])
        prediction = model.predict(message_vector)

        result = "🚨 This is SPAM!" if prediction[0] == 1 else "✅ This is NOT Spam."
        return render_template('index.html', prediction=result)

# Step 5: Run the app
if __name__ == '__main__':
    app.run(debug=True)
