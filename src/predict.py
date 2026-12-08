from pathlib import Path
import joblib, pandas as pd
ROOT=Path(__file__).resolve().parents[1]; MODEL=ROOT/'models'/'linear_regression.joblib'
def main():
 if not MODEL.exists(): raise FileNotFoundError('Run python src/train.py first')
 bundle=joblib.load(MODEL); sample=pd.DataFrame([{'area_sqft':1500,'bedrooms':3,'bathrooms':2,'age_years':5}])
 value=bundle['model'].predict(sample[bundle['features']])[0]
 print(f'Estimated synthetic-demo price: {value:,.2f}')
if __name__=='__main__': main()
