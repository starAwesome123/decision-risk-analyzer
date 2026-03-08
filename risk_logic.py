import random

def generate_random_event():

    normal_events = [
        {"name": "Car Repair", "impact": -1200},
        {"name": "Medical Expense", "impact": -800},
        {"name": "Home Repair", "impact": -1000},
        {"name": "Salary Bonus", "impact": 1500}
    ]

    major_events = [
        {"name": "Job Loss", "impact": -3000},
        {"name": "Major Medical Emergency", "impact": -5000}
    ]

    # probabilities
    roll = random.random()

    if roll < 0.05:
        return random.choice(major_events)

    elif roll < 0.30:
        return random.choice(normal_events)

    else:
        return {"name": "No Event", "impact": 0}
    


class RiskAnalyzer:
    def __init__(self, income, expenses, emergency_fund):
        self.income = income
        self.expenses = expenses
        self.emergency_fund = emergency_fund

        self.validate_inputs()

    # -----------------------
    # Validation
    # -----------------------
    def validate_inputs(self):
        if self.income <= 0:
            raise ValueError("Income must be positive.")
        if self.expenses < 0:
            raise ValueError("Expenses cannot be negative.")
        if self.emergency_fund < 0:
            raise ValueError("Emergency fund cannot be negative.")

    # -----------------------
    # Core Calculations
    # -----------------------
    def calculate_pressure_ratio(self):
        return self.expenses / self.income

    def calculate_survival_months(self):
        if self.expenses == 0:
            return float("inf")
        return self.emergency_fund / self.expenses

    # -----------------------
    # Risk Classification
    # -----------------------
    def classify_risk(self):
        survival = self.calculate_survival_months()
        pressure = self.calculate_pressure_ratio()

        if survival < 1 or pressure > 0.75:
            return "Risky"
        elif survival < 3 or pressure > 0.6:
            return "Moderate"
        else:
            return "Stable"

    # -----------------------
    # Purchase Evaluation
    # -----------------------
    def evaluate_purchase(self, cost, expense_type, urgency="low"):
        """
        expense_type: "medical", "essential", "luxury"
        urgency: "low", "medium", "high"
        """

        new_emergency_fund = self.emergency_fund - cost

        if new_emergency_fund < 0:
            return {
                "decision": "Reject",
                "reason": "Insufficient funds."
            }

        # Simulate new survival
        new_survival = new_emergency_fund / self.expenses
        new_pressure = self.calculate_pressure_ratio()

        # Core logic
        if expense_type == "medical":
            return {
                "decision": "Approve",
                "reason": "Health priority overrides financial optimization."
            }

        if expense_type == "essential":
            if new_survival >= 1:
                return {
                    "decision": "Approve",
                    "reason": "Essential expense within survivable range."
                }
            else:
                return {
                    "decision": "Caution",
                    "reason": "Essential but reduces buffer below safe threshold."
                }

        if expense_type == "luxury":
            if new_survival >= 3 and new_pressure <= 0.6:
                return {
                    "decision": "Approve",
                    "reason": "Financially stable enough for discretionary spending."
                }
            else:
                return {
                    "decision": "Delay",
                    "reason": "Luxury expense would weaken financial stability."
                }

        return {
            "decision": "Unknown",
            "reason": "Invalid expense type."
        }

    # -----------------------
    # Full Analysis
    # -----------------------
    def analyze(self):
        return {
            "income": self.income,
            "expenses": self.expenses,
            "emergency_fund": self.emergency_fund,
            "pressure_ratio": round(self.calculate_pressure_ratio(), 2),
            "survival_months": round(self.calculate_survival_months(), 2),
            "risk_level": self.classify_risk()
        }
    
    def simulate_finances(self, months):

        event = generate_random_event()

        savings = self.emergency_fund
        history = []

        for month in range(1, months + 1):

            income_variation = self.income * random.uniform(-0.1, 0.1)
            current_income = self.income + income_variation

            expense_variation = self.expenses * random.uniform(-0.15, 0.15)
            current_expenses = self.expenses + expense_variation

            savings += current_income - current_expenses
            savings += event["impact"]

            analyzer = RiskAnalyzer(
                current_income,
                current_expenses,
                savings
            )

            result = analyzer.analyze()

            history.append({
                "month": month,
                "income": round(current_income, 2),
                "expenses": round(current_expenses, 2),
                "savings": round(savings, 2),
                "event": event["name"],
                "risk_level": result["risk_level"]
            })

        return history
    
    def simulate_purchase_impact(self, purchase_cost, expense_type, months=12):

        # Baseline simulation (no purchase)
        baseline = self.simulate_finances(months)

        # Simulation after purchase
        new_fund = self.emergency_fund - purchase_cost

        if new_fund < 0:  
            return {
                "decision": "Reject",
                "reason": "Purchase exceeds available emergency funds."
            }
        
        after_purchase_analyzer = RiskAnalyzer(
            self.income,
            self.expenses,
            new_fund
        )
            
        purchase_simulation = after_purchase_analyzer.simulate_finances(months)

    # Count risk outcomes
        baseline_risky = sum(1 for m in baseline if m["risk_level"] == "Risky")
        purchase_risky = sum(1 for m in purchase_simulation if m["risk_level"] == "Risky")

        return {
            "baseline_risky_months": baseline_risky,
            "purchase_risky_months": purchase_risky,
            "difference": purchase_risky - baseline_risky
        }