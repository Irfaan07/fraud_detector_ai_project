
import pandas as pd
from xgboost import XGBClassifier
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import numpy as np

def train_fraud_model():
    """Train and save fraud detection model"""
    print("Loading training data...")
    
    # Load data
    data = pd.read_csv('uploads/sample_data.csv')
    print(f"Dataset shape: {data.shape}")
    print(f"Fraud cases: {data['is_fraud'].sum()}, Legitimate cases: {(1-data['is_fraud']).sum()}")
    
    # Prepare features and target
    X = data[['transaction_amount', 'time_since_last_txn', 'wallet_age', 'num_txns_last_24hr']]
    y = data['is_fraud']
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print("Training XGBoost model...")
    # Create and train model
    model = XGBClassifier(
        random_state=42,
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1
    )
    model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Save model
    with open('models/fraud_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print("\nModel saved to models/fraud_model.pkl")
    return model

if __name__ == '__main__':
    train_fraud_model()
 
