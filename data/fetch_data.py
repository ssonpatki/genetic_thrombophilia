# data/fetch_data.py
from sklearn.datasets import fetch_openml

def load_thrombosis_data():
    data = fetch_openml(data_id=43520, as_frame=True)
    df = data.frame
    print(f"Dataset shape: {df.shape}")
    print(df.head())
    return df

if __name__ == "__main__":
    df = load_thrombosis_data()