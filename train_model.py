import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 1: Load the dataset
data = pd.read_csv("spam.csv", encoding='latin-1')
data = data[['v1', 'v2']]
data.columns = ['label', 'message']
data['label'] = data['label'].map({'ham': 0, 'spam': 1})

# Step 2: Prepare the data
X = data['message']
y = data['label']

# Step 3: Vectorize the text
vectorizer = CountVectorizer()
X_counts = vectorizer.fit_transform(X)

# Step 4: Train the model
model = MultinomialNB()
model.fit(X_counts, y)

# Step 5: Save the model and vectorizer using pickle
with open('model.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)

with open('vectorizer.pkl', 'wb') as vectorizer_file:
    pickle.dump(vectorizer, vectorizer_file)

print("✅ Model and Vectorizer saved successfully!")
