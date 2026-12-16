# 🍲 Food Demand Prediction

How much food should a kitchen prepare next week? Make too much and it goes to waste. Make too little and customers leave without their order. This project uses past sales data to estimate how many orders each meal will get at each fulfilment centre.

## 🚀 Live Demo

**Try it here:** https://food-demand-vishwanath.streamlit.app

Pick a centre, a meal and a week to see the predicted orders. You can also change the price or switch promotions on and off to see what happens to demand.

## What the app does

- Predicts orders for weeks 146 to 155
- Lets you test different prices and promotions
- Shows the discount and expected sales value
- Charts the forecast for all the coming weeks
- Offers a few color themes to choose from

## What you can do with this project

**In the live app**

- Check how many orders a meal may get at a particular centre in a coming week
- Raise or lower the price and watch how the forecast changes
- Try an email promotion or a homepage feature before running it for real
- Compare weeks to spot when demand is likely to be higher

**In a food business**

- Plan how much raw material to buy
- Cut down on wasted food
- Decide how many staff are needed in busy weeks
- Choose which meals to promote

**As a student or developer**

- Run the notebook to see each step from raw data to prediction
- Try other models or add new features
- Use it as a starting point for forecasting sales of other products

The forecasts are estimates, so use them as a guide alongside your own judgement.

## The data

| File | What's inside |
|---|---|
| `train.csv` | Orders, prices and promotions for weeks 1 to 145 |
| `test.csv` | Weeks 146 to 155, without order numbers |
| `meal_info.csv` | Category and cuisine of each meal |
| `fulfilment_center_info.csv` | Location, type and area of each centre |

## How I built it

1. Joined the meal and centre details to the sales data.
2. Looked at how demand changes by week and food category.
3. Added useful clues, such as the discount, the usual price and past orders.
4. Compared Ridge Regression, Decision Tree, Random Forest and Gradient Boosting on weeks 136 to 145.
5. Chose Random Forest and saved a smaller version of it for the app.

## Results

The smaller Random Forest (30 trees, at least 20 samples per leaf) scored:

| Measure | Score |
|---|---|
| RMSLE | 0.524 |
| MAE | 70.2 orders |
| R² | 0.818 |

In simple terms, a prediction is off by about 70 orders on average. These weeks were also used to choose the settings, so results on new data may be a little lower.

## Run it on your computer

```bash
git clone https://github.com/zorevishwanath/restaurant_demand_prediction.git
cd restaurant_demand_prediction
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Built with

- **Machine Learning:** supervised regression, mainly Random Forest
- **Language:** Python
- **Libraries:** pandas, NumPy, scikit-learn, joblib, Matplotlib
- **App and tools:** Streamlit, Jupyter Notebook, GitHub

## What I'd like to add next

- Holiday and festival information
- Weather data
- Regular updates with new weekly sales

## Author

**Vishwanath**: [GitHub](https://github.com/zorevishwanath)
