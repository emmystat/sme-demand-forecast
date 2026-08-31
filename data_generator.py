import numpy as np
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Date range for 1 year of daily records
dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
n_days = len(dates)

# Define Nigerian Public Holidays for 2025 (Fixed & Major Movable approximations)
nigerian_holidays_2025 = [
    "2025-01-01", # New Year's Day
    "2025-03-31", # Eid al-Fitr (approx)
    "2025-04-18", # Good Friday
    "2025-04-21", # Easter Monday
    "2025-05-01", # Workers' Day
    "2025-06-12", # Democracy Day
    "2025-06-07", # Eid al-Adha / Sallah (approx)
    "2025-10-01", # Independence Day
    "2025-12-25", # Christmas Day
    "2025-12-26"  # Boxing Day
]
holiday_dates = pd.to_datetime(nigerian_holidays_2025)

# Identify Sundays and Public Holidays
is_sunday = (dates.dayofweek == 6)
is_holiday = dates.isin(holiday_dates)
is_closed_day = is_sunday | is_holiday

# Base daily demand parameters
base_demand = np.random.poisson(lam=18, size=n_days)

# Inject local Nigerian market patterns
months = dates.month
days = dates.day
is_december = (months == 12).astype(int)
is_payday = ((days >= 25) | (days <= 2)).astype(int)

# Adjust demand based on patterns
daily_demand = base_demand + (is_december * 15) + (is_payday * 8)

# Force demand to 0 (or very low) on Sundays and Public Holidays (physical store closed)
daily_demand[is_closed_day] = 0

# Simulate erratic supplier lead times (in days) reflecting local logistics
lead_times = np.random.choice([2, 3, 5, 7, 10, 14], size=n_days, p=[0.2, 0.3, 0.2, 0.15, 0.1, 0.05])

# Simulate inventory mechanics
starting_stock = np.zeros(n_days)
ending_stock = np.zeros(n_days)
restocked_qty = np.zeros(n_days)

current_stock = 120  # Initial inventory
pending_shipment = 0
delivery_countdown = 0

for i in range(n_days):
    starting_stock[i] = current_stock
    
    # Check if a shipment arrives (suppliers usually don't deliver on Sundays/holidays either)
    if delivery_countdown > 0:
        delivery_countdown -= 1
        if delivery_countdown == 0 and not is_closed_day[i]:
            current_stock += pending_shipment
            pending_shipment = 0
        elif delivery_countdown == 0 and is_closed_day[i]:
            # Push delivery to the next open business day
            delivery_countdown = 1 

    # Fulfill demand
    sales = min(current_stock, daily_demand[i])
    current_stock -= sales
    ending_stock[i] = current_stock

    # Trigger a restock if stock drops below threshold and no order is pending
    if current_stock < 35 and delivery_countdown == 0 and not is_closed_day[i]:
        restocked_qty[i] = np.random.randint(60, 150)
        pending_shipment = restocked_qty[i]
        delivery_countdown = lead_times[i]

# Programmatically label the states
active_demand = daily_demand[daily_demand > 0]
avg_demand = np.mean(active_demand)

labels = []
for i in range(n_days):
    if is_closed_day[i]:
        labels.append("Closed")
    elif ending_stock[i] == 0 or (daily_demand[i] > starting_stock[i] + restocked_qty[i]):
        labels.append("Understock")
    elif ending_stock[i] > (avg_demand * 3):
        labels.append("Overstock")
    else:
        labels.append("Optimal")

# Compile into a DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Day_Of_Week": dates.day_name(),
    "Is_Closed": is_closed_day,
    "Daily_Demand": daily_demand,
    "Starting_Stock": starting_stock,
    "Restocked_Qty": restocked_qty,
    "Lead_Time": lead_times,
    "Ending_Stock": ending_stock,
    "Inventory_Status": labels
})

#print(df[df["Is_Closed"] == True].head(5)) # Check how closed days look
#print(df["Inventory_Status"].value_counts())



from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / 'data'
DATA_FILE.mkdir(exist_ok=True)

df.to_csv(DATA_FILE / 'simulated_sme_data.csv', index=False)
print("Data Generated....")
