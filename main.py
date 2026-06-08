# main.py
from data.fetch_data import load_thrombosis_data
from utils.preprocessing import clean_and_scale
from models.ann_model import build_ann, train_model
from models.evaluate import evaluate_model
from sklearn.model_selection import train_test_split

def main():
    df = load_thrombosis_data()

    X, y = clean_and_scale(df)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = build_ann(input_dim=X_train.shape[1])
    history = train_model(model, X_train, y_train)

    acc, cm, report = evaluate_model(model, X_test, y_test)
    print("Accuracy:", acc)
    print("Confusion Matrix:\n", cm)
    print("Classification Report:\n", report)

if __name__ == "__main__":
    main()