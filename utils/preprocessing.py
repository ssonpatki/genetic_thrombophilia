# utils/preprocessing.py
from sklearn.preprocessing import StandardScaler
import pandas as pd
import numpy as np

def clean_and_scale(df, target_col='thrombosis'):
    # Handle missing values
    df = df.fillna(df.median())
    
    # Split features and target
    X = df.drop(target_col, axis=1)
    y = df[target_col].astype(int)
    
    # Standardize numeric features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y
