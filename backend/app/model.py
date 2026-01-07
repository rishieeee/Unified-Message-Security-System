import os
import joblib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "spam_classifier.joblib")
DATASET_PATH = os.path.join(BASE_DIR, "..", "..", "data", "dataset.csv")

class SpamClassifier:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        """Loads the model from disk or trains a new one if not found."""
        if os.path.exists(MODEL_PATH):
            logger.info("Loading existing model...")
            self.model = joblib.load(MODEL_PATH)
        else:
            logger.info("No model found. Training a new model from dataset...")
            self.train_model_from_dataset()

    def train_model_from_dataset(self):
        """Trains the model using the CSV dataset."""
        if not os.path.exists(DATASET_PATH):
            logger.error(f"Dataset not found at {DATASET_PATH}")
            raise FileNotFoundError(f"Dataset not found at {DATASET_PATH}. Please ensure data/dataset.csv exists.")

        logger.info(f"Loading dataset from {DATASET_PATH}...")
        try:
            df = pd.read_csv(DATASET_PATH)
            
            # Simple preprocessing
            df.dropna(subset=['text', 'label'], inplace=True)
            df['text'] = df['text'].astype(str)
            
            # Map labels if needed, or rely on string labels (MultinomialNB handles generic y if strings, 
            # but usually better to integer encode, though sklearn pipelines handle string targets often too.
            # However, for 'predict_proba', classes_ are stored. 
            # Let's map spam=1, ham=0 explicitly for consistency with prediction logic which assumes 1=Spam)
            
            # Check values
            # If labels are 'spam'/'ham', map them.
            # Assuming 'spam' -> 1, 'ham' -> 0
            df['label_id'] = df['label'].map({'spam': 1, 'ham': 0})
            
            # Fallback if map fails (e.g. unknown labels), drop them
            df.dropna(subset=['label_id'], inplace=True)

            X_train = df['text'].values
            y_train = df['label_id'].values

            logger.info(f"Training on {len(X_train)} samples...")

            pipeline = Pipeline([
                ('vectorizer', CountVectorizer()),
                ('classifier', MultinomialNB())
            ])
            
            pipeline.fit(X_train, y_train)
            self.model = pipeline
            self.save_model()
            logger.info("Model training complete and saved.")
            
        except Exception as e:
            logger.error(f"Failed to train model: {e}")
            raise e

    def save_model(self):
        """Saves current model to disk."""
        joblib.dump(self.model, MODEL_PATH)
        logger.info(f"Model saved to {MODEL_PATH}")

    def predict(self, text: str) -> dict:
        """Predicts simple spam probability for any message."""
        if not self.model:
            raise ValueError("Model not initialized")
            
        prediction = self.model.predict([text])[0]
        proba = self.model.predict_proba([text])[0]
        
        # Class 1 is Spam
        spam_probability = proba[1]
        
        return {
            "is_spam": bool(prediction == 1),
            "confidence": float(spam_probability),
            "label": "Spam" if prediction == 1 else "Ham"
        }

    def train(self, texts, labels):
        """Allows re-training/updating (simplified)."""
        # In a real system, you'd likely do partial_fit or full retrain on a larger set
        # For this exercise, we'll just fit a new pipeline if we wanted to support user-driven full retraining
        pass
