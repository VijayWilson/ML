import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Dataset (no extra column of 1s needed for bias)
X = np.array([
    [2, 1, 1],
    [1, 2, 0],
    [3, 0, 2]
])
y = np.array([15, 12, 18])

# 2. Initialize and train the model
model = LinearRegression()
model.fit(X, y)

# 3. Extract weights and bias
w = model.coef_
b = model.intercept_

# 4. Evaluate with MSE
y_pred = model.predict(X)
mse = mean_squared_error(y, y_pred)

print(f"Mean Squared Error: {mse:.6f}")
print(f"Weights: {w.round(2)}")
print(f"Bias: {b:.2f}")

# 5. Predict on a sample (note the 2D array format [[2, 1, 1]])
expected = model.predict([[2, 1, 1]])
print(f"Calorie of smoothie1 is {expected[0]:.2f}")
