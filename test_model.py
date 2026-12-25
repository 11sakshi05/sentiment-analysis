import joblib
from src.preprocessing import clean_text

# 1. Load exported artifacts
vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
model = joblib.load('models/sentiment_model.pkl')

print("✅ Artifacts loaded successfully!\n")

# 2. Define custom test sentences
sample_reviews = [
    "The movie was absolutely masterclass! Stunning visuals and great plot.",
    "Boring storyline, terrible pacing, and awful acting. Waste of time.",
    "It was okay, not the best but certainly enjoyable."
]

# 3. Predict sentiment
for review in sample_reviews:
    cleaned = clean_text(review)
    vectorized = vectorizer.transform([cleaned])
    
    prediction = model.predict(vectorized)[0]
    prob = model.predict_proba(vectorized)[0]
    
    label = "Positive 😊" if prediction == 1 else "Negative 😠"
    confidence = prob[prediction] * 100
    
    print(f"Review: '{review}'")
    print(f"Result: {label} (Confidence: {confidence:.2f}%)\n")