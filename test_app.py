#!/usr/bin/env python3
"""
Test script for the fraud detection application
"""
import os
import pandas as pd
import pickle
from app import load_model

def test_model_loading():
    """Test if the model can be loaded"""
    print("Testing model loading...")
    model = load_model()
    if model is None:
        print("❌ Model loading failed!")
        return False
    print("✅ Model loaded successfully!")
    return True

def test_sample_data():
    """Test if sample data exists and is valid"""
    print("\nTesting sample data...")
    try:
        df = pd.read_csv('uploads/sample_data.csv')
        required_columns = ['transaction_amount', 'time_since_last_txn', 'wallet_age', 'num_txns_last_24hr', 'is_fraud']
        
        for col in required_columns:
            if col not in df.columns:
                print(f"❌ Missing column: {col}")
                return False
        
        print(f"✅ Sample data valid! Shape: {df.shape}")
        print(f"   Fraud cases: {df['is_fraud'].sum()}")
        print(f"   Genuine cases: {(1-df['is_fraud']).sum()}")
        return True
        
    except Exception as e:
        print(f"❌ Sample data error: {str(e)}")
        return False

def test_prediction():
    """Test if predictions can be made"""
    print("\nTesting prediction functionality...")
    try:
        # Load model and data
        model = load_model()
        df = pd.read_csv('uploads/sample_data.csv')
        
        # Make predictions
        X = df[['transaction_amount', 'time_since_last_txn', 'wallet_age', 'num_txns_last_24hr']]
        predictions = model.predict(X[:5])  # Test with first 5 rows
        probabilities = model.predict_proba(X[:5])
        
        print(f"✅ Predictions successful!")
        print(f"   Sample predictions: {predictions}")
        print(f"   Sample probabilities shape: {probabilities.shape}")
        return True
        
    except Exception as e:
        print(f"❌ Prediction error: {str(e)}")
        return False

def test_directories():
    """Test if all required directories exist"""
    print("\nTesting directory structure...")
    required_dirs = ['models', 'static', 'templates', 'uploads']
    
    for dir_name in required_dirs:
        if not os.path.exists(dir_name):
            print(f"❌ Missing directory: {dir_name}")
            return False
    
    print("✅ All directories exist!")
    return True

def main():
    """Run all tests"""
    print("🧪 Running Fraud Detection App Tests")
    print("=" * 40)
    
    tests = [
        test_directories,
        test_sample_data,
        test_model_loading,
        test_prediction
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"Tests completed: {passed}/{len(tests)} passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! The application is ready to run.")
        print("\nTo start the application:")
        print("1. Run: python app.py")
        print("2. Open browser to: http://127.0.0.1:5000")
    else:
        print("❌ Some tests failed. Please check the issues above.")

if __name__ == '__main__':
    main()