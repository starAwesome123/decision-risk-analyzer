from risk_logic import RiskAnalyzer

analyzer = RiskAnalyzer(3000, 1800, 2000)

result = analyzer.simulate_purchase_impact(
    purchase_cost=2000,
    expense_type="luxury",
    months=12
)

print("\nPurchase Impact Simulation")
print(result)


history = analyzer.simulate_finances(12)

for m in history:
    print(m)