
from flask import Flask, render_template, request, redirect, session, send_file, flash, jsonify
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import shap
import os
from werkzeug.utils import secure_filename
import logging

app = Flask(__name__)
app.secret_key = 'fraudsecret_change_in_production'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Ensure required directories exist
os.makedirs('uploads', exist_ok=True)
os.makedirs('static', exist_ok=True)
os.makedirs('models', exist_ok=True)

def load_model():
    """Load the trained fraud detection model"""
    try:
        with open('models/fraud_model.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        logger.error("Model file not found. Please train the model first by running fraud_model.py")
        return None
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            flash('No file uploaded')
            return redirect('/')
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect('/')
        
        # Secure filename
        filename = secure_filename(file.filename)
        
        # Read CSV file
        try:
            df = pd.read_csv(file)
        except Exception as e:
            flash(f'Error reading CSV file: {str(e)}')
            return redirect('/')
        
        # Validate required columns
        required_columns = ['transaction_amount', 'time_since_last_txn', 'wallet_age', 'num_txns_last_24hr']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            flash(f'Missing required columns: {missing_columns}')
            return redirect('/')
        
        # Load model
        model = load_model()
        if model is None:
            flash('Model not available. Please train the model first.')
            return redirect('/')
        
        # Make predictions
        X = df[required_columns]
        df['Prediction'] = model.predict(X)
        df['Confidence'] = model.predict_proba(X)[:, 1]
        df['Risk_Level'] = df['Confidence'].apply(lambda x: 'High' if x > 0.7 else 'Medium' if x > 0.3 else 'Low')
        
        # Save results
        result_path = os.path.join('uploads', 'result.csv')
        df.to_csv(result_path, index=False)
        
        # Generate SHAP explanations
        try:
            explainer = shap.Explainer(model)
            shap_values = explainer(X)
            
            # Create SHAP summary plot
            plt.figure(figsize=(10, 6))
            shap.plots.beeswarm(shap_values, show=False)
            plt.tight_layout()
            plt.savefig('static/shap_summary.png', dpi=150, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            logger.warning(f"Error generating SHAP plots: {str(e)}")
        
        # Generate pie chart
        try:
            fraud_count = len(df[df['Prediction'] == 1])
            genuine_count = len(df[df['Prediction'] == 0])
            
            plt.figure(figsize=(8, 8))
            labels = ['Genuine', 'Fraud']
            sizes = [genuine_count, fraud_count]
            colors = ['#28a745', '#dc3545']
            
            plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
            plt.title('Fraud Detection Results')
            plt.axis('equal')
            plt.tight_layout()
            plt.savefig('static/pie_chart.png', dpi=150, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            logger.warning(f"Error generating pie chart: {str(e)}")
        
        # Calculate statistics
        total_transactions = len(df)
        fraud_transactions = fraud_count
        fraud_percentage = (fraud_transactions / total_transactions) * 100
        total_amount = df['transaction_amount'].sum()
        fraud_amount = df[df['Prediction'] == 1]['transaction_amount'].sum()
        
        stats = {
            'total_transactions': total_transactions,
            'fraud_transactions': fraud_transactions,
            'fraud_percentage': round(fraud_percentage, 2),
            'total_amount': round(total_amount, 2),
            'fraud_amount': round(fraud_amount, 2)
        }
        
        return render_template('dashboard.html', 
                             tables=[df.to_html(classes='table table-striped table-bordered', index=False)], 
                             titles=df.columns.values,
                             stats=stats)
    
    except Exception as e:
        logger.error(f"Error in upload: {str(e)}")
        flash(f'An error occurred: {str(e)}')
        return redirect('/')

@app.route('/download/csv')
def download_csv():
    try:
        result_path = os.path.join('uploads', 'result.csv')
        if os.path.exists(result_path):
            return send_file(result_path, as_attachment=True, download_name='fraud_detection_results.csv')
        else:
            flash('No results file found. Please upload and analyze data first.')
            return redirect('/')
    except Exception as e:
        logger.error(f"Error downloading file: {str(e)}")
        flash('Error downloading file')
        return redirect('/')

@app.route('/uploads/sample_data.csv')
def download_sample():
    """Serve the sample CSV file"""
    try:
        sample_path = os.path.join('uploads', 'sample_data.csv')
        if os.path.exists(sample_path):
            return send_file(sample_path, as_attachment=True, download_name='sample_data.csv')
        else:
            flash('Sample file not found.')
            return redirect('/')
    except Exception as e:
        logger.error(f"Error downloading sample file: {str(e)}")
        flash('Error downloading sample file')
        return redirect('/')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == 'admin' and password == 'admin123':
            session['logged_in'] = True
            flash('Login successful!')
            return redirect('/')
        else:
            flash('Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('Logged out successfully')
    return redirect('/')

@app.errorhandler(413)
def too_large(e):
    flash('File too large. Maximum size is 16MB.')
    return redirect('/'), 413

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
