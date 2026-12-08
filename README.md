# House Price Prediction

A supervised machine-learning project using Linear Regression to estimate house prices from property features. It demonstrates exploratory data analysis, preprocessing, training, and evaluation.

## Quick start
```bash
pip install -r requirements.txt
python src/generate_demo_data.py
python src/eda.py
python src/train.py
python src/predict.py
```

## Dataset
The generator creates a **synthetic demonstration dataset** with area, bedrooms, bathrooms, age, and a generated target price. It allows the complete pipeline to run without an external dataset. It is not real property-market data and must not be used for actual valuation.

To use a real dataset, provide `data/houses.csv` with columns: `area_sqft, bedrooms, bathrooms, age_years, price`.

## Project steps
1. Generate or provide housing data.
2. Explore distributions and correlations.
3. Split into training and test sets.
4. Train a Linear Regression model.
5. Evaluate with MAE, RMSE, and R².
6. Save the model and run a sample prediction.

## Project structure
- `src/generate_demo_data.py`: synthetic demo data generator.
- `src/eda.py`: exploratory analysis and plot.
- `src/train.py`: training and evaluation.
- `src/predict.py`: example prediction.

## Local smoke-test result

The included synthetic-data pipeline was run end-to-end: data generation, EDA/plot creation, model training, and sample prediction all completed successfully. On the generated 1,000-row synthetic dataset, one run produced MAE 193,480.09, RMSE 243,822.88, and R² 0.9791. These are **demo-only results**, not real-estate-market performance; results may differ if the dataset or split changes. The sample prediction was 4,154,448.74 in the synthetic target-price units.

A GitHub Actions workflow (`.github/workflows/house-price-pipeline.yml`) also runs the full pipeline on pushes and pull requests to `main`.

No performance score is claimed for real property-market data until the model is run against a documented real dataset.

## License
MIT
