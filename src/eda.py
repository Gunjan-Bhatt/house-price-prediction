from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'/'houses.csv'
def main():
 if not DATA.exists(): raise FileNotFoundError('Run python src/generate_demo_data.py first')
 df=pd.read_csv(DATA); print(df.head()); print(df.describe()); print(df.corr(numeric_only=True))
 out=ROOT/'reports'/'price_vs_area.png'; out.parent.mkdir(parents=True,exist_ok=True)
 plt.scatter(df.area_sqft,df.price,alpha=.5); plt.xlabel('Area (sq ft)'); plt.ylabel('Price'); plt.title('Area vs synthetic house price'); plt.tight_layout(); plt.savefig(out); print('Saved',out)
if __name__=='__main__': main()
