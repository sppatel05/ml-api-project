import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

# Dummy data
X = np.array([[20, 30000], [25, 50000], [30, 70000]])
y = np.array([20000, 40000, 60000])

model = LinearRegression()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)