from data_loader import load_crypto
from features import add_rsi, add_direction
from model import get_xy

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

df = load_crypto()
df = add_rsi(df)
df = add_direction(df)

# Drop rows with NaN (from RSI/shift)
df = df.dropna()

X, y = get_xy(df)

# Train-test split (time series safe)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
#the model will learn from the first 800 days (Training) and then 
#try to guess what happened in the last 200 days (Testing)
#shuffle=False to prevent Data Leakage

scaler = StandardScaler() #mean 0 and variance 1
X_train = scaler.fit_transform(X_train) # Learn and transform training data
X_test = scaler.transform(X_test)       # Transform test data using the same scale

# Model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predictions
preds = model.predict(X_test)
accuracy = accuracy_score(y_test, preds)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, preds))
#map of where the model succeeded vs. where it failed (ex: did it miss more "Up" days or "Down" days)

print("\nClassification Report:")
print(classification_report(y_test, preds))
#Precision (how many of its "Up" guesses were right) and Recall (how many of the actual "Up" days it caught)

# Baseline: always predict the most common class
#(like just "up" for all cases)
#If model's accuracy is < baseline, the model isn't actually learning anything useful yet. 
#Beating the baseline is your first major victory
baseline_pred = [y_train.mode()[0]] * len(y_test)
baseline_acc = accuracy_score(y_test, baseline_pred)
print(f"\nBaseline Accuracy: {baseline_acc * 100:.2f}%")


feature_names = X.columns
coefficients = model.coef_[0]
print("\nFeature Importance:")
for name, coef in zip(feature_names, coefficients):
    print(f"{name}: {coef:.4f}")
#Positive coef → increases probability of price going UP
#Negative coef → increases probability of price going DOWN