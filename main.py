"""Budget forecast variance monitor.

Deterministic, standard library only. Synthetic demo data only.
"""


def variance_rows(budget, actuals):
    """Compare budget and actual values by department and category."""
    actual_by_key = {(row["department"], row["category"]): float(row["amount"])
                     for row in actuals}
    rows = []
    for row in budget:
        key = (row["department"], row["category"])
        budget_value = float(row["amount"])
        actual_value = actual_by_key.get(key, 0.0)
        variance = round(actual_value - budget_value, 2)
        variance_pct = round(variance / budget_value * 100, 2) if budget_value else 0.0
        # For costs, spending below budget is favourable.
        label = "favourable" if variance <= 0 else "adverse"
        rows.append({"department": row["department"], "category": row["category"],
                     "budget": budget_value, "actual": actual_value,
                     "variance": variance, "variance_pct": variance_pct, "label": label})
    return rows


def variance_flags(rows, threshold_pct=10.0, threshold_eur=5000.0):
    """Flag variances large enough to need an owner explanation."""
    flags = []
    for row in rows:
        if abs(row["variance_pct"]) >= threshold_pct and abs(row["variance"]) >= threshold_eur:
            flags.append({"department": row["department"], "category": row["category"],
                          "variance_pct": row["variance_pct"], "variance": row["variance"],
                          "label": row["label"], "action": "owner explanation required"})
    return sorted(flags, key=lambda item: abs(item["variance"]), reverse=True)


def rolling_forecast(recent_actuals, planned_changes, months=3):
    """Forecast future months from the recent average plus planned changes."""
    if not recent_actuals:
        raise ValueError("recent_actuals must not be empty")
    average = sum(recent_actuals) / len(recent_actuals)
    forecast = []
    for index in range(months):
        change = planned_changes[index] if index < len(planned_changes) else 0.0
        forecast.append(round(average + change, 2))
    return forecast


def full_year_outlook(actual_to_date, forecast):
    """Combine actuals already booked with the remaining forecast."""
    total = round(sum(actual_to_date) + sum(forecast), 2)
    return {"actual_to_date": round(sum(actual_to_date), 2),
            "forecast_remaining": round(sum(forecast), 2), "full_year": total}


def demo_data():
    budget = [
        {"department": "Finance", "category": "Software", "amount": 20000},
        {"department": "People", "category": "Recruitment", "amount": 30000},
        {"department": "Operations", "category": "Office", "amount": 15000},
        {"department": "Product", "category": "Cloud", "amount": 40000},
    ]
    actuals = [
        {"department": "Finance", "category": "Software", "amount": 19500},
        {"department": "People", "category": "Recruitment", "amount": 39000},
        {"department": "Operations", "category": "Office", "amount": 14200},
        {"department": "Product", "category": "Cloud", "amount": 46000},
    ]
    return budget, actuals


def main():
    budget, actuals = demo_data()
    rows = variance_rows(budget, actuals)
    print("Budget variance monitor")
    for row in rows:
        print(row["department"], row["category"], "budget", row["budget"],
              "actual", row["actual"], "variance pct", row["variance_pct"], row["label"])
    print("Flags:", variance_flags(rows))
    forecast = rolling_forecast([98000, 102000, 105000], [3000, 3000, 6000], months=3)
    print("Rolling forecast:", forecast)
    print("Full year outlook:", full_year_outlook([98000, 102000, 105000], forecast))


if __name__ == "__main__":
    main()
