from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data'/'houses.csv'
def main():
 rng=np.random.default_rng(42); n=1000
 area=rng.integers(500,3500,n); beds=rng.integers(1,6,n); baths=rng.integers(1,4,n); age=rng.integers(0,40,n)
 noise=rng.normal(0,250000,n)
 price=np.maximum(1800*area+350000*beds+250000*baths-18000*age+noise,500000)
 df=pd.DataFrame({'area_sqft':area,'bedrooms':beds,'bathrooms':baths,'age_years':age,'price':price.round(0)})
 OUT.parent.mkdir(parents=True,exist_ok=True); df.to_csv(OUT,index=False); print(f'Created synthetic demo data: {OUT}')
if __name__=='__main__': main()
