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