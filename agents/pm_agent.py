class ProductManager:
    def __init__(self):
        self.name = "Product Manager"
        self.success_criteria = {
            "crash_rate_max": 1.0,  # 1%
            "retention_min": 60.0,  # 60%
            "positive_sentiment_min": 50.0  # 50%
        }
    
    def decide(self, all_findings):
        print(f"\n[{self.name}] Making final decision...")
        
        # Extract metrics safely, defaulting to None if missing
        crash_rate = all_findings.get("crash_rate")
        if crash_rate is None:
            crash_rate = 0.0  # Default assume no crashes if not reported
            
        retention = all_findings.get("retention")
        if retention is None:
            retention = 100.0 # Default assume good retention if not reported
            
        positive_sentiment = all_findings.get("positive_sentiment")
        if positive_sentiment is None:
            positive_sentiment = 100.0 # Default assume good sentiment if not reported
        
        # Check each criterion
        crash_ok = crash_rate <= self.success_criteria["crash_rate_max"]
        retention_ok = retention >= self.success_criteria["retention_min"]
        sentiment_ok = positive_sentiment >= self.success_criteria["positive_sentiment_min"]
        
        critical_issues = False
        if crash_rate >= 5.0 or retention <= 40.0 or positive_sentiment <= 30.0:
            critical_issues = True
            
        rationale = []
        if crash_ok:
            rationale.append(f"Crash rate ({crash_rate}%) is acceptable (<= {self.success_criteria['crash_rate_max']}%).")
        else:
            rationale.append(f"Crash rate ({crash_rate}%) is TOO HIGH (limit {self.success_criteria['crash_rate_max']}%).")
            
        if retention_ok:
            rationale.append(f"Retention ({retention}%) is acceptable (>= {self.success_criteria['retention_min']}%).")
        else:
            rationale.append(f"Retention ({retention}%) is TOO LOW (limit {self.success_criteria['retention_min']}%).")
            
        if sentiment_ok:
            rationale.append(f"Positive sentiment ({positive_sentiment}%) is acceptable (>= {self.success_criteria['positive_sentiment_min']}%).")
        else:
            rationale.append(f"Positive sentiment ({positive_sentiment}%) is TOO LOW (limit {self.success_criteria['positive_sentiment_min']}%).")

        # Make decision
        if crash_ok and retention_ok and sentiment_ok:
            decision = "PROCEED"
            rationale_summary = "All success criteria are met. The rollout looks stable and users are responding well."
        elif critical_issues:
            decision = "ROLLBACK"
            rationale_summary = "Critical metric thresholds have been breached. We must roll back immediately to protect user experience."
        else:
            decision = "PAUSE"
            rationale_summary = "Some criteria missed but not at critical levels. Let's pause the rollout and investigate the issues."
        
        print(f"\n  DECISION: {decision}")
        print(f"  Rationale: {rationale_summary}")
        for r in rationale:
            print(f"    - {r}")
        
        decision_dict = {
            "decision": decision,
            "rationale": rationale_summary,
            "details": rationale
        }
        
        return decision_dict

if __name__ == "__main__":
    pm = ProductManager()
    
    # Test PROCEED
    print("\n--- Test PROCEED ---")
    pm.decide({
        "crash_rate": 0.5,
        "retention": 80.0,
        "positive_sentiment": 85.0
    })
    
    # Test PAUSE
    print("\n--- Test PAUSE ---")
    pm.decide({
        "crash_rate": 2.5,
        "retention": 50.0,
        "positive_sentiment": 45.0
    })
    
    # Test ROLLBACK
    print("\n--- Test ROLLBACK ---")
    pm.decide({
        "crash_rate": 6.0,
        "retention": 35.0,
        "positive_sentiment": 25.0
    })
