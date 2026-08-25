import numpy as np
import pandas as pd

def generate(n=20000, seed=42):
    rng = np.random.default_rng(seed)
    amount = np.round(rng.lognormal(7.0, 1.0, n), 2)
    hour = rng.integers(0, 24, n)
    velocity = rng.poisson(2.5, n) + 1
    distance = np.round(rng.exponential(25, n), 2)
    new_device = rng.binomial(1, .12, n)
    foreign_ip = rng.binomial(1, .08, n)
    merchant_risk = np.round(rng.beta(2, 8, n), 3)

    score = (
        -4.0
        + .000025 * amount
        + .22 * velocity
        + .9 * new_device
        + 1.0 * foreign_ip
        + .035 * distance
        + 2.2 * merchant_risk
        + 1.0 * ((hour <= 5) | (hour >= 23))
    )
    p = 1 / (1 + np.exp(-score))
    fraud = rng.binomial(1, np.clip(p, 0, .98))

    df = pd.DataFrame({
        "transaction_id": np.arange(1, n + 1),
        "amount": amount,
        "hour": hour,
        "velocity_1h": velocity,
        "distance_from_home_km": distance,
        "new_device": new_device,
        "foreign_ip": foreign_ip,
        "merchant_risk": merchant_risk,
        "fraud": fraud
    })
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    df.to_csv("data/raw/transactions.csv", index=False)
    return df

if __name__ == "__main__":
    from pathlib import Path
    generate()
    print("Generated data/raw/transactions.csv")
