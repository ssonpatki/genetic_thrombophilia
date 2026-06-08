# Week Three Progress


### File Structure
genetic-thrombophilia-prediction/
|
|-- data/
│   |-- fetch_data.py          # Script to download/load dataset from OpenML
│
|-- notebooks/
│   |-- exploration.ipynb      # EDA, preprocessing, feature engineering
│
|-- models/
│   |-- ann_model.py           # ANN architecture, compile, train
│   |-- evaluate.py            # Evaluate model, plot metrics, confidence
│
|-- utils/
│   |-- preprocessing.py       # Scaling, encoding, missing value handling
│   |-- visualization.py       # Plots, correlation heatmaps, training curves
│
|-- requirements.txt           # Python packages
|-- README.md                  # Project description, pipeline, instructions
|-- main.py                    # Script to run full pipeline end-to-end


### Notes about files

* data/fetch_data.py: keeps dataset fetching separate → easy to swap datasets later.
* utils/preprocessing.py: standardizes and cleans data → ensures reproducibility.
* models/ann_model.py: defines a modular ANN → easy to expand (add layers, tune hyperparameters).
* models/evaluate.py: separates evaluation → can later add SHAP/LIME or confidence-based review.
* main.py: one-click end-to-end run → good for GitHub and portfolio.