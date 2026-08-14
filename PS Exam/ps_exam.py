# ============================================
# PROJECT SCHOOL FILTER TEST - PRACTICE
# Linear Regression + Data Preprocessing
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ============================================
# 1. LOAD DATASET
# ============================================

df = pd.read_csv("02_height_vs_weight.csv")

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== LAST 5 ROWS ==========")
print(df.tail())

print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all"))


# ============================================
# 2. DATA PREPROCESSING
# ============================================

print("\n========== MISSING VALUES BEFORE CLEANING ==========")
print(df.isnull().sum())


# Convert invalid text values to NaN
for col in [
    "height_cm",
    "exercise_hours_per_week",
    "diet_score",
    "weight_kg"
]:
    df[col] = pd.to_numeric(
        df[col].replace(["?", "unknown"], np.nan),
        errors="coerce"
    )


# Clean gender column
df["gender_male"] = df["gender_male"].replace({
    "0kg": "0",
    "1kg": "1",
    "1 units": "1",
    "0.0": "0",
    "100.0": np.nan,
    "?": np.nan
})

df["gender_male"] = pd.to_numeric(
    df["gender_male"],
    errors="coerce"
)


# Remove impossible values

# Height should be within a reasonable range
df.loc[
    ~df["height_cm"].between(100, 250),
    "height_cm"
] = np.nan


# Exercise hours per week should be reasonable
df.loc[
    ~df["exercise_hours_per_week"].between(0, 20),
    "exercise_hours_per_week"
] = np.nan


# Diet score should be between 0 and 10
df.loc[
    ~df["diet_score"].between(0, 10),
    "diet_score"
] = np.nan


print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())


# ============================================
# HANDLE MISSING VALUES
# ============================================

# Target variable cannot be missing
df = df.dropna(subset=["weight_kg"])


# Input features
features = [
    "height_cm",
    "exercise_hours_per_week",
    "diet_score",
    "gender_male"
]


# Fill missing feature values with median
for col in features:
    df[col] = df[col].fillna(df[col].median())


print("\n========== DATA AFTER PREPROCESSING ==========")
print(df.head())

print("\nShape after preprocessing:")
print(df.shape)


# ============================================
# MEAN, MEDIAN AND MODE
# ============================================

print("\n========== MEAN ==========")
print(df.mean(numeric_only=True))

print("\n========== MEDIAN ==========")
print(df.median(numeric_only=True))

print("\n========== MODE ==========")
print(df.mode(numeric_only=True).iloc[0])


# ============================================
# 3. IDENTIFY X AND Y
# ============================================

X = df[features]

y = df["weight_kg"]


print("\n========== INPUT X ==========")
print(X.head())

print("\n========== OUTPUT Y ==========")
print(y.head())

print("\n========== SHAPE OF X ==========")
print(X.shape)

print("\n========== SHAPE OF Y ==========")
print(y.shape)


# ============================================
# 4. COLUMNS TO KEEP / DROP
# ============================================

print("\n========== COLUMNS ==========")
print(df.columns)

print("\nColumns used as input:")
print(features)

print("\nTarget column:")
print("weight_kg")

# We don't include irrelevant columns such as IDs/names
# if they exist in the dataset.


# ============================================
# 5. COVARIANCE
# ============================================

print("\n========== COVARIANCE ==========")

covariance = df.cov(numeric_only=True)

print(covariance)


# Find highest covariance excluding diagonal
cov_matrix = covariance.copy()

for i in range(len(cov_matrix)):
    cov_matrix.iloc[i,i] = np.nan

max_cov_pair = cov_matrix.stack().abs().idxmax()

print("\nHighest covarience variables:")
print(max_cov_pair)

print(
    "Covariance value:",
    covariance.loc[max_cov_pair[0],max_cov_pair[1]]
)


# ============================================
# 6. CORRELATION
# ============================================

print("\n========== CORRELATION ==========")

correlation = df.corr(numeric_only=True)

print(correlation)


# Find highest correlation excluding diagonal
corr_matrix = correlation.copy()

for i in range(len(corr_matrix)):
    corr_matrix.iloc[i,i] = np.nan  

max_corr_pair = corr_matrix.stack().abs().idxmax()

print("\nHighest correlation variables:")
print(max_corr_pair)

print(
    "Correlation value:",
    correlation.loc[max_corr_pair[0], max_corr_pair[1]]
)


# ============================================
# 7. STANDARDIZATION
# ============================================

print("\n========== STANDARDIZATION ==========")

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

X_scaled = pd.DataFrame(
    X_scaled,
    columns=X.columns
)

print(X_scaled.head())


# NOTE:
# Standardization is applied to input features.
# We normally don't standardize the target variable
# for this basic Linear Regression exercise.


# ============================================
# 8. TRAIN-TEST SPLIT
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\n========== TRAIN / TEST SHAPES ==========")

print("X_train:", X_train.shape)
print("X_test :", X_test.shape)
print("y_train:", y_train.shape)
print("y_test :", y_test.shape)


# ============================================
# 9. LINEAR REGRESSION MODEL
# ============================================

model = LinearRegression()


# fit() trains the model
model.fit(X_train, y_train)


print("\n========== MODEL TRAINED ==========")

print("Coefficients:")
print(model.coef_)

print("\nIntercept:")
print(model.intercept_)


# ============================================
# 10. PREDICT OUTPUT
# ============================================

y_pred = model.predict(X_test)

print("\n========== PREDICTIONS ==========")

print(y_pred)


# Display actual vs predicted
comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print("\n========== ACTUAL VS PREDICTED ==========")
print(comparison)


# ============================================
# 11. ERROR CALCULATION
# ============================================

print("\n========== ERROR ==========")

errors = y_test.values - y_pred

print(errors)


# ============================================
# 12. MAE
# ============================================

mae = mean_absolute_error(
    y_test,
    y_pred
)

print("\n========== MAE ==========")
print(mae)


# ============================================
# 13. MSE
# ============================================

mse = mean_squared_error(
    y_test,
    y_pred
)

print("\n========== MSE ==========")
print(mse)


# ============================================
# 14. RMSE
# ============================================

rmse = np.sqrt(mse)

print("\n========== RMSE ==========")
print(rmse)


# ============================================
# 15. R-SQUARED
# ============================================

r2 = r2_score(
    y_test,
    y_pred
)

print("\n========== R² SCORE ==========")
print(r2)


# ============================================
# 16. BOXPLOT
# ============================================

print("\n========== BOXPLOT ==========")

df.boxplot(
    column="weight_kg"
)

plt.title("Weight Distribution")
plt.ylabel("Weight (kg)")
plt.show()


# Boxplot for height
df.boxplot(
    column="height_cm"
)

plt.title("Height Distribution")
plt.ylabel("Height (cm)")
plt.show()


# ============================================
# 17. CROSSTAB
# ============================================

print("\n========== CROSSTAB ==========")

# Convert gender to readable labels
gender_labels = df["gender_male"].map({
    0: "Female",
    1: "Male"
})

# Create categories based on weight
weight_category = pd.cut(
    df["weight_kg"],
    bins=[0, 60, 80, 100, np.inf],
    labels=["Below 60", "60-80", "80-100", "Above 100"]
)

cross_table = pd.crosstab(
    gender_labels,
    weight_category
)

print(cross_table)


# ============================================
# 18. FINAL MODEL SUMMARY
# ============================================

print("\n============================================")
print("             FINAL MODEL RESULTS")
print("============================================")

print("MAE  :", mae)
print("MSE  :", mse)
print("RMSE :", rmse)
print("R²   :", r2)

print("\nModel equation:")

print(
    "Weight =",
    model.intercept_,
    "+",
    model.coef_[0], "* Height",
    "+",
    model.coef_[1], "* Exercise",
    "+",
    model.coef_[2], "* Diet",
    "+",
    model.coef_[3], "* Gender"
)
      
