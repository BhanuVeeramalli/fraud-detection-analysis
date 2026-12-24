"""Create synthetic (practice) transaction data. No real customer data is used."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 20000

df = pd.DataFrame({
    "transaction_id": np.arange(1, n + 1),
    "customer_id": rng.integers(1000, 3000, n),
    "amount": rng.lognormal(7, 1, n).round(2),
    "hour": rng.integers(0, 24, n),
    "merchant_category": rng.choice(["grocery", "electronics", "travel", "fashion", "fuel"], n),
    "is_international": rng.binomial(1, 0.08, n),
    "previous_txns_24h": rng.poisson(2, n),
})

# Fraud is more likely for large, night-time, international or rapid transactions
score = (-5.5
         + 1.8 * (df["amount"] > 4000)
         + 1.5 * (df["hour"] < 5)
         + 2.0 * df["is_international"]
         + 1.6 * (df["previous_txns_24h"] > 4))
df["is_fraud"] = rng.binomial(1, 1 / (1 + np.exp(-score)))

# Add some missing values so there is something to clean
df.loc[rng.choice(n, 200, replace=False), "amount"] = np.nan

df.to_csv("transactions.csv", index=False)
print(f"Saved {n} rows, fraud rate {df['is_fraud'].mean():.2%}")
