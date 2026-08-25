def explain_transaction(row, fraud_probability):
    reasons = []
    if row["new_device"]: reasons.append("new device")
    if row["foreign_ip"]: reasons.append("foreign IP")
    if row["velocity_1h"] >= 6: reasons.append("high transaction velocity")
    if row["amount"] >= 20000: reasons.append("unusually high amount")
    if row["merchant_risk"] >= .5: reasons.append("high-risk merchant")
    if row["hour"] <= 5 or row["hour"] >= 23: reasons.append("unusual transaction time")

    score = round(float(fraud_probability) * 100, 1)
    decision = "BLOCK" if score >= 80 else "REVIEW" if score >= 50 else "ALLOW"
    return score, decision, reasons or ["no major risk signals"]
