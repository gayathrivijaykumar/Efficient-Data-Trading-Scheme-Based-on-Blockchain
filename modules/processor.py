import pandas as pd
import numpy as np
import io

class DataProcessor:
    @staticmethod
    def generate_mock_dataset():
        """Generates a synthetic trading dataset."""
        data = {
            'timestamp': pd.date_range(start='2024-01-01', periods=100, freq='h'),
            'price': np.random.uniform(100, 500, size=100),
            'volume': np.random.randint(1, 50, size=100),
            'quality_score': np.random.uniform(0, 1, size=100)
        }
        return pd.DataFrame(data)

    @staticmethod
    def apply_verification_algos(df):
        """Simulates ZKVerifier quality checks."""
        
        # 1. FIX: Convert timestamp column to datetime objects
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # 2. Algorithm: Statistical Freshness
        # Now strftime will work because 'timestamp' is a date object
        freshness = df['timestamp'].max().strftime('%Y-%m-%d')
        
        # 3. Algorithm: Quality Mean
        avg_quality = df['quality_score'].mean()
        
        # 4. Algorithm: Anomaly Detection
        anomalies = df[df['price'] > 480].count()['price']
        
        return {
            "avg_quality": round(float(avg_quality), 2),
            "anomalies": int(anomalies),
            "freshness": freshness,
            "status": "Verified" if avg_quality > 0.5 else "Rejected"
        }