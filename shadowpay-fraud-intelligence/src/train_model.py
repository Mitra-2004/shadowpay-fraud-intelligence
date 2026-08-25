from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

FEATURES = ["amount","hour","velocity_1h","distance_from_home_km",
            "new_device","foreign_ip","merchant_risk"]

df = pd.read_csv("data/raw/transactions.csv")
X, y = df[FEATURES], df["fraud"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=.2, random_state=42, stratify=y
)

prep = ColumnTransformer([
    ("num", StandardScaler(), ["amount","hour","velocity_1h","distance_from_home_km","merchant_risk"]),
    ("bin", "passthrough", ["new_device","foreign_ip"])
])

models = {
    "logistic": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "random_forest": RandomForestClassifier(
        n_estimators=250, random_state=42, class_weight="balanced", n_jobs=-1
    )
}

Path("models").mkdir(exist_ok=True)
for name, model in models.items():
    pipe = Pipeline([("prep", prep), ("model", model)])
    pipe.fit(X_train, y_train)
    prob = pipe.predict_proba(X_test)[:, 1]
    print(name, "ROC-AUC:", round(roc_auc_score(y_test, prob), 4))
    print(classification_report(y_test, (prob >= .5).astype(int)))
    joblib.dump(pipe, f"models/{name}.joblib")

print("Models saved in models/")
