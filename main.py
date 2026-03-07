from risk_logic import RiskAnalyzer

analyzer = RiskAnalyzer(
    income=3000,
    expenses=1800,
    emergency_fund=6000
)

print("Financial Overview:")
print(analyzer.analyze())

print("\nPurchase Evaluation:")
result = analyzer.evaluate_purchase(
    cost=4000,
    expense_type="medical",
    urgency="low"
)

print(result)


analyzer = RiskAnalyzer(3000, 1800, 6000)

history = analyzer.simulate_finances(12)

for m in history:
    print(m)