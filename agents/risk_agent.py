class RiskOfficer:
    def __init__(self):
        self.name = "Risk Officer"

    def review(self, data_findings, marketing_findings):
        print(f"\n[{self.name}] Challenging assumptions...")
        
        challenges = []
        missing_data = []
        risks_if_proceed = []
        risks_if_pause = []
        
        # Convert findings to lower string representations so we can blindly search for keywords
        data_context = str(data_findings).lower()
        marketing_context = str(marketing_findings).lower()
        
        # Question the data findings
        if "crash" in data_context:
            print("Question: Is the crash rate platform-specific? Are we looking at OS versions?")
            challenges.append("Need platform/device breakdown of crash rate.")
            missing_data.append("Detailed OS and device-level crash logs.")
            risks_if_proceed.append("Continuing to serve crashing feature will permanently damage app store metrics.")
            risks_if_pause.append("Reverting back may require a forced client downgrade.")
            
        if "latency" in data_context:
            print("  → Question: Are we positive the latency spike is DB saturation? What if it's the new AI compression?")
            challenges.append("Identify exact choke-point of latency (Network vs ML Inference).")
            missing_data.append("Backend trace logs for the new upload API endpoints.")
            risks_if_proceed.append("API timeouts could trigger cascading failure across other microservices.")
            
        if "payment" in data_context:
            print("  → Question: We see payment drop-off. Are the Stripe charges actually failing, or are users just abandoning due to slowness?")
            challenges.append("Verify if payment drops are checkout-abandonment vs genuine gateway blockages.")
            missing_data.append("Funnel analytics overlay with latency timing.")

        # Question the marketing findings    
        if "frustrat" in marketing_context or "high" in marketing_context:
            print("  → Question: Are these frustrated users free-tier or premium subscribers?")
            challenges.append("Quantify churn risk specifically among paying users correlated to negative feedback.")
            risks_if_proceed.append("Heavy brand damage and measurable revenue drop due to angry premium cancellations.")
            
        if "positive" in marketing_context or "happy" in marketing_context:
            print("  → Question: If people are happy, is it possible only a vocal minority is experiencing the bug?")
            challenges.append("Measure the 'silent majority' feature adoption success rate vs explicit complainers.")

        print("  → Generating risk portfolio summary...")
        
        # Provide base safety nets if nothing gets caught
        if not risks_if_proceed:
            risks_if_proceed.append("Unforeseen edge-case failures at scale.")
        if not risks_if_pause:
            risks_if_pause.append("Wasted marketing ad-spend and delayed quarterly feature timeline.")
        if not missing_data:
            missing_data.append("Current competitor performance benchmarks.")
            
        return {
            "questions": list(set(challenges)),
            "risks_if_proceed": list(set(risks_if_proceed)),
            "risks_if_pause": list(set(risks_if_pause)),
            "missing_data": list(set(missing_data))
        }

# Example sanity check execution
if __name__ == "__main__":
    pass
