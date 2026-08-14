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

df = pd.read_csv("PS Exam/06_temperature_vs_hotchocolate_sales.csv")

print(df.head)
print(df.tail)

df=df.replace({
    "?":np.nan,
    "100kg":np.nan,
    "unknown":np.nan,


})

for col in df.columns:
    df[col]=pd.to_numeric(
        df[col],
        errors="coerce"
    )

df.loc[~df["temperature_C"].between(0,100),
       "temperature_C"]=np.nan

df.loc[~df["humidity_pct"].between(0,100),
       "humidity_pct"]=np.nan



df.drop_duplicates()

df.dropna(subset="hotchoc_sales")

features=["temperature_C","humidity_pct","wind_speed_kmh"]

for col in features:
    df[col]=df[col].fillna(df[col].median())

df["is_weekend"]=df["is_weekend"].fillna(df["is_weekend"].mode().iloc[0])

print(df.head)
print(df.tail)


X=df[["temperature_C","humidity_pct"]]

Y=df["hotchoc_sales"]

print(X.shape)
print(Y.shape)

covariance=df.cov(numeric_only=True)
print("Covariance:")
print(covariance)

cov_matrix=covariance.copy()

for i in range(len(cov_matrix)):
    cov_matrix.iloc[i,i]=np.nan

max_cov_pair=cov_matrix.stack().abs().idxmax()

print(cov_matrix)
print(max_cov_pair)

correlation = df.corr(numeric_only=True)

corr_matrix = correlation.copy()

for i in range(len(corr_matrix)):
    corr_matrix.iloc[i,i]=np.nan

max_corr_pair = corr_matrix.stack().abs().idxmax()
print(corr_matrix)
print(max_corr_pair)
print(correlation.loc[max_corr_pair[0],max_corr_pair[1]])


scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)

X_scaled=pd.DataFrame(
    X_scaled,
    columns=X.columns
)
print("Scaled:")
print(X_scaled)



df=df.dropna()
print(df.isnull().sum())

X_train,X_test,Y_train,Y_test = train_test_split(
    X_scaled,
    Y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train,Y_train)
print("Model Trained Successfully!")

Y_pred = model.predict(X_test)

print(Y_pred)