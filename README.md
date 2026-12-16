# 🍲 Food Demand Prediction

Predicts the number of orders for each meal at each fulfilment centre for the next 10 weeks.

## 🚀 Live Demo
[Open the app](https://food-demand-vishwanath.streamlit.app)

## 📌 Problem Statement
Food businesses need to know how much to prepare. Too much food causes waste, and too little means lost orders.

## 📂 Dataset
| File | Description |
|---|---|
| `train.csv` | Past orders, prices and promotions (weeks 1–145) |
| `test.csv` | Weeks to predict (146–155) |
| `meal_info.csv` | Meal category and cuisine |
| `fulfilment_center_info.csv` | Centre location, type and area |

`train.csv` and `test.csv` are not included in this repository.

## ⚙️ Workflow
Load data → Explore → Create features → Train models → Compare → Predict → Deploy

## 📊 Model Comparison
Validation on weeks 136–145:

| Model | RMSLE | MAE | R² |
|---|---|---|---|
| Random Forest | 0.525 | 70.8 | 0.814 |
| Gradient Boosting | 0.534 | 74.6 | 0.777 |
| Decision Tree | 0.621 | 85.2 | 0.728 |
| Ridge | 0.643 | 101.1 | -0.098 |

The app uses a smaller Random Forest (30 trees, minimum 20 rows per leaf): RMSLE 0.524, MAE 70.2, R² 0.818. These settings were chosen on the same validation weeks.

## ✨ App Features
- Select centre, meal and week
- Try different prices and promotions
- View the forecast chart and download it as CSV
- Choose a color theme

## 🛠️ Tools Used
Python, pandas, NumPy, Matplotlib, scikit-learn, Jupyter Notebook and Streamlit

## ▶️ Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## 🔮 Future Scope
- Add holiday, festival and weather data
- Update the model with new weekly orders

## 👤 Author
Vishwanath ([GitHub](https://github.com/zorevishwanath))
