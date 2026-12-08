from pathlib import Path
import joblib, numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'/'houses.csv'; MODEL=ROOT/'models'/'linear_regression.joblib'
FEATURES=['area_sqft','bedrooms','bathrooms','age_years']
def main():
 if not DATA.exists(): raise FileNotFoundError('Run python src/generate_demo_data.py first')
 df=pd.read_csv(DATA).dropna(subset=FEATURES+['price']); Xtr,Xte,ytr,yte=train_test_split(df[FEATURES],df.price,test_size=.2,random_state=42)
 model=LinearRegression().fit(Xtr,ytr); pred=model.predict(Xte)
 print(f'MAE: {mean_absolute_error(yte,pred):,.2f}'); print(f'RMSE: {np.sqrt(mean_squared_error(yte,pred)):,.2f}'); print(f'R2: {r2_score(yte,pred):.4f}')
 MODEL.parent.mkdir(parents=True,exist_ok=True); joblib.dump({'model':model,'features':FEATURES},MODEL); print('Saved',MODEL)
if __name__=='__main__': main()
