# Fraud Detection AI System

A machine learning-powered web application for detecting fraudulent blockchain wallet transactions using XGBoost and SHAP explanations.

## Features

- **AI-Powered Detection**: Uses XGBoost machine learning model for accurate fraud detection
- **Visual Analytics**: Interactive dashboard with charts and statistics
- **SHAP Explanations**: Understand model decisions with SHAP feature importance plots
- **Easy Upload**: Simple CSV file upload interface
- **Downloadable Reports**: Export results as CSV files
- **Real-time Analysis**: Get instant fraud detection results

## Requirements

- Python 3.8 or higher
- Dependencies listed in `requirements.txt`

## Quick Start

### Windows Users
1. Double-click `setup_and_run.bat` to automatically install dependencies and start the application
2. Open your browser to `http://127.0.0.1:5000`

### Manual Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Train the model:
   ```bash
   python fraud_model.py
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser to `http://127.0.0.1:5000`

## CSV Format

Your CSV file must contain these columns:

| Column Name | Description |
|-------------|-------------|
| `transaction_amount` | Amount of the transaction |
| `time_since_last_txn` | Time since last transaction (minutes) |
| `wallet_age` | Age of the wallet (days) |
| `num_txns_last_24hr` | Number of transactions in last 24 hours |

### Example CSV:
```csv
transaction_amount,time_since_last_txn,wallet_age,num_txns_last_24hr
150,30,365,10
999,5,200,20
250,60,400,5
```

## Model Details

- **Algorithm**: XGBoost (Extreme Gradient Boosting)
- **Features**: 4 transaction-related features
- **Output**: Binary classification (Fraud/Genuine) with confidence scores
- **Explainability**: SHAP values for feature importance

## Dashboard Features

- **Statistics Cards**: Overview of total transactions, fraud count, and percentages
- **Distribution Charts**: Visual breakdown of fraud vs genuine transactions
- **Feature Importance**: SHAP plots showing which features influence predictions
- **Detailed Results**: Complete transaction analysis with risk levels

## File Structure

```
fraud_detector_ai_project/
├── app.py                 # Main Flask application
├── fraud_model.py         # Model training script
├── requirements.txt       # Python dependencies
├── setup_and_run.bat     # Windows setup script
├── README.md             # This file
├── models/               # Trained models directory
├── static/               # Generated charts and plots
├── templates/            # HTML templates
│   ├── index.html        # Upload page
│   ├── dashboard.html    # Results page
│   └── login.html        # Login page
└── uploads/              # File uploads and results
    └── sample_data.csv   # Sample dataset
```

## Security Notes

- Default login: username=`admin`, password=`admin123`
- Change default credentials in production
- File uploads are limited to 16MB
- Only CSV files are accepted

## Troubleshooting

1. **Model not found error**: Run `python fraud_model.py` to train the model first
2. **Import errors**: Install dependencies with `pip install -r requirements.txt`
3. **CSV format errors**: Ensure your CSV has the required columns
4. **Port conflicts**: Change the port in `app.py` if 5000 is in use

## 🚀 Deployment

Ready to deploy your fraud detection system online? Check out our comprehensive [Deployment Guide](DEPLOYMENT.md) with multiple options:

- **Heroku** (Recommended for beginners)
- **Railway** (Modern platform) 
- **Render** (Free web services)
- **PythonAnywhere** (Python-focused)
- **Docker** (Advanced deployments)

### Quick Deploy Options:

[![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/yourusername/fraud-detection-ai)

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template/fraud-detection-ai)

**Live Demo**: [Your deployed app URL here]

## License

This project is for educational and demonstration purposes.
