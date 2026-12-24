"""Clean the data, create features, train a model and export results for Power BI."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.read_csv("transactions.csv").drop_duplicates(subset="transaction_id")

# Feature engineering
df["is_night"] = (df["hour"] < 5).astype(int)
df["high_frequency"] = (df["previous_txns_24h"] > 4).astype(int)

numeric = ["amount", "hour", "previous_txns_24h", "is_international", "is_night", "high_frequency"]
categorical = ["merchant_category"]
X, y = df[numeric + categorical], df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)

# Missing values are filled using the training data only (avoids data leakage)
prep = ColumnTransformer([
    ("num", Pipeline([("fill", SimpleImputer(strategy="median")),
                      ("scale", StandardScaler())]), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
])

# class_weight="balanced" because fraud cases are rare
model = Pipeline([("prep", prep),
                  ("clf", LogisticRegression(class_weight="balanced", max_iter=1000))])
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Confusion matrix:\n", confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, digits=3))

# Export scored test transactions for the dashboard
out = df.loc[X_test.index].copy()
out["fraud_probability"] = model.predict_proba(X_test)[:, 1].round(4)
out["predicted_fraud"] = pred
out.to_csv("scored_transactions.csv", index=False)
print("Saved scored_transactions.csv")
