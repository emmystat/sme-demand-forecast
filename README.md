# 📊 SME Demand Forecasting 

An end-to-end machine learning MVP designed to help Small and Medium Enterprises (SMEs) in Nigeria resolve chronic inventory bottlenecks by predicting **Overstock**, **Understock**, and **Optimal** stock states using historical sales patterns and local market constraints.

---

## 🚀 1. Introduction to the Project
Small and medium-scale retailers form the backbone of commerce in Nigeria. However, managing inventory effectively remains a persistent challenge. This project delivers a predictive analytics prototype that translates raw sales behaviors into clear, automated business intelligence alerts to optimize working capital and prevent stockouts.

---

## 🎯 2. The Problem Being Solved
Local retail store owners (provision shops, supermarkets, and pharmacies) frequently struggle with inventory visibility due to a lack of affordable, digitized point-of-sale systems. This leads to two major economic drains:
* **Understocking:** Sudden stockouts result in unfulfilled demand, lost daily revenue, and customer churn.
* **Overstocking:** Excess stock ties up limited cash flow in stagnant goods, exposing the business to inflation losses, storage limits, and product spoilage. 

This model acts as an early-warning system to flag these risks proactively.

---

## 🛠️ 3. Key Features
* **Localized Synthetic Data Simulation:** Generates robust daily retail datasets built around Nigerian economic behavior (month-end paydays, holiday closures, and festive surges).
* **Time-Series Feature Engineering:** Utilizes lag metrics (`Demand_Lag_1`, `Demand_Lag_7`) and rolling averages (`Rolling_Mean_7`) to model shifting demand patterns.
* **3-Class Operational Classifier:** Categorizes business days into **Optimal (0)**, **Overstock Risk (1)**, and **Understock Risk (2)**.
* **Chronological Split Validation:** Trains on past data and evaluates strictly on future data to mimic real-world deployment accuracy.
* **Visual Diagnostic Dashboard:** Plots historical and forecasted inventory trends with color-coded risk alerts.

---

## ⚙️ 4. How It Was Built
1. **Data Pipeline & Simulation:** Programmed a Python data generator using `NumPy` and `Pandas` to simulate demand equations factoring in local supply chain frictions and Nigerian public holidays.
2. **Data Cleaning & Preprocessing:** Filtered out closed days (Sundays and public holidays) to focus training strictly on active operating hours.
3. **Model Training:** Deployed a **Random Forest Classifier** via `scikit-learn` to evaluate multi-class probabilities based on starting stock, lead times, and rolling demand.

---

## 📦 5. Installation & Setup Instructions

### Clone the repository:
```bash
git clone https://github.com/emmaneyboy/sme-demand-forecast.git
cd sme-demand-forecast

```

### Install dependencies:

```bash
pip install -r requirements.txt

```

### Run the pipeline:

Open the Jupyter Notebook or Google Colab environment and execute the script sequentially to generate data, train the model, and view evaluation plots.

---

## 📷 6. Screenshots & Links

* <a href='notebook/sme-demand-forecast.ipynb'>Project Notebook</a>
* <p align="center">
  <img src='output/forecast.png' alt='Forecast'>
</p>

---

## 💡 7. Challenges and Lessons Learned

* **Challenge:** Complete absence of open-source retail inventory databases tailored to local markets.
* *Lesson Learned:* Mastering synthetic data generation allowed me to explicitly define business constraints and build a functioning MVP from scratch.


* **Challenge:** Avoiding data leakage in time-series classification.
* *Lesson Learned:* Implementing a strict chronological train/test split rather than random shuffling proved crucial for realistic evaluation metrics.