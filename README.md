# Natural Gas Price Estimator
### JPMorgan Chase Quantitative Research Virtual Experience — Task 1

## Project Overview
This project analyzes historical natural gas prices and builds a function 
to estimate the price of natural gas for any given date, including dates 
beyond the available dataset.

## Dataset
- **Source:** JPMorgan Chase Forage Quantitative Research Simulation
- **Range:** October 31, 2020 — September 30, 2024
- **Frequency:** Monthly (month-end observations)

## Methodology
1. **Data Loading & Parsing** — CSV loaded using pandas with proper 
   datetime formatting
2. **Exploratory Analysis** — Time series visualization to identify 
   long-term trend and seasonal patterns
3. **Interpolation** — Linear interpolation via SciPy for estimating 
   prices within the historical range
4. **Forecasting** — Linear regression trend line via NumPy for 
   estimating prices beyond the historical range

## Key Function
```python
estimate_price(date) → float
```
Accepts any date as a `pd.Timestamp` and returns an estimated natural 
gas price. Automatically switches between interpolation and forecasting 
depending on whether the date falls within or beyond the historical data.

## Libraries Required
- pandas
- numpy
- matplotlib
- scipy

## How to Run
1. Place `Nat_Gas.csv` in the same folder as `hello_world.py`
2. Run the script: `python hello_world.py`
3. When prompted, enter a date in `YYYY-MM-DD` format
4. The estimated natural gas price for that date will be printed

## User Input
When the script runs, it will pause and ask:
Enter a Date (YYYY - MM - DD):

Type any date between October 2020 and September 2025 and press Enter. 
This also works with dates after September 2025. This works by using a line of best fit to predict future values.
The program will return an estimated price for the date you put down.

## Example Output

Enter a date (YYYY-MM-DD): 2023-06-15

11.23
Enter a date (YYYY-MM-DD): 2025-03-15

12.95