from flask import Flask, render_template, jsonify
import random
import io
import pandas as pd
app = Flask(__name__)

@app.route('/')
def dashboard():
    # Mock data for visualizations
    report_data = {
        "labels": ["Mon", "Tue", "Wed", "Thu", "Fri"],
        "trade_volumes": [12, 19, 3, 5, 2],
        "zk_verifications": [100, 150, 80, 120, 90],
        "reputation_scores": [85, 88, 92, 90, 95]
    }
    return render_template('dashboard.html', data=report_data)

@app.route('/api/stats')
def get_stats():
    return jsonify({
        "total_datasets": 142,
        "active_trades": 12,
        "governance_proposals": 4
    })

from flask import request, redirect, url_for
from modules.processor import DataProcessor

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    
    # Process the CSV
    df = pd.read_csv(file)
    stats = DataProcessor.apply_verification_algos(df)
    
    # In a real app, this would update the DataRegistry
    return render_template('results.html', stats=stats, table=df.head().to_html(classes='table table-striped'))

@app.route('/generate-sample')
def generate_sample():
    df = DataProcessor.generate_mock_dataset()
    # Save to buffer to simulate a download/upload
    proxy = io.StringIO()
    df.to_csv(proxy, index=False)
    return proxy.getvalue(), 200, {
        'Content-Type': 'text/csv',
        'Content-Disposition': 'attachment; filename=sample_dataset.csv'
    }
if __name__ == '__main__':
    app.run(debug=True)