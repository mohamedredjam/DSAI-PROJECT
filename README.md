# Flight Delay Project

Predicting flight delays using the BTS 2025 dataset.

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Place the dataset at `data/raw/BTS_2025.csv`.

## Workflow
1. `notebooks/01_data_understanding.ipynb`
2. `notebooks/02_data_cleaning.ipynb`
3. `notebooks/03_eda.ipynb`
4. `notebooks/04_feature_engineering.ipynb`
5. `notebooks/05_modeling.ipynb`

## Scripts
```bash
python -m src.train
python -m src.predict
```
