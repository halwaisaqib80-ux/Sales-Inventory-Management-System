import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Sample monthly sales data
months = np.array([1,2,3,4,5,6]).reshape(-1,1)

sales = np.array([20000,25000,30000,35000,40000,45000])

model = LinearRegression()

model.fit(months, sales)

future_month = np.array([[7]])

prediction = model.predict(future_month)

print("Predicted Sales:", prediction[0])