import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
import numpy as np

df = pd.read_csv('Nat_Gas.csv')
print(df.head())
print(df.dtypes)

df['Dates'] = pd.to_datetime(df['Dates'], format='%m/%d/%y')

df = df.sort_values('Dates').reset_index(drop=True)
print(df.head())
print(df.dtypes)

df['Days'] = (df['Dates'] - df['Dates'].min()).dt.days 
interpolator = interp1d(df['Days'], df['Prices'])
print(interpolator(45))
print(df.head())

coeffs = np.polyfit(df['Days'], df['Prices'], 1)
def estimate_price(date): 
    days = (date - df['Dates'].min()).days
    if date <= df['Dates'].max():
        return interpolator(days)
    else:
        return np.polyval(coeffs, days)

print(estimate_price(pd.Timestamp('2022-03-15')))
print(estimate_price(pd.Timestamp('2026-03-15')))

date_input = input("Enter a date (YYYY-MM-DD): ")
print(estimate_price(pd.Timestamp(date_input)))


plt.plot(df['Dates'], df['Prices'])
plt.title('Natural Gas Prices (Oct 2020 - Sep 2024)')
plt.xlabel('Date')
plt.ylabel('Price ($/MMBtu)')
plt.xticks(rotation=45)
plt.tight_layout()
print(coeffs)
plt.show()  