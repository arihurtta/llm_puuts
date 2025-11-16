import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

# Read data from CSV file into a DataFrame
df = pd.read_csv('output.csv')

# Convert date column to datetime if needed
df['date'] = pd.to_datetime(df['date'])

# Create lagged versions of dynamic feature kuusitukki_m3
num_lags = 3  # Number of lagged time steps to consider
for i in range(1, num_lags + 1):
    df[f'kuusitukki_m3_lag{i}'] = df['kuusitukki_m3'].shift(i)

# Drop rows with NaN resulting from lagged features
df = df.dropna()

# Split data into features (X) and target variable (y)
X = df.drop(['kutEm3', 'date', 'month'], axis=1)  # Exclude non-numeric columns if needed
y = df['kutEm3']

# Split data into training and testing sets (preserving time series order)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

# Initialize and train a model (e.g., Random Forest Regressor)
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Predict on test data
y_pred = model.predict(X_test)

# Calculate Mean Squared Error
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Create a DataFrame to store actual and predicted values for plotting
results_df = pd.DataFrame({'Actual': y_test.values, 'Predicted': y_pred})

# Plot actual vs. predicted values
plt.figure(figsize=(10, 6))
sns.lineplot(data=results_df)
plt.title('Actual vs. Predicted kutEm3')
plt.xlabel('Time Step')
plt.ylabel('kutEm3 Value')
plt.legend(['Actual', 'Predicted'])
plt.show()
