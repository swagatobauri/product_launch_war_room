import sys
import os
import pandas as pd
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



try:
    from tools.metric_analyzer import analyze_metric
except ImportError:
    print("Could not import analyze_metric. Make sure the tools directory is in the path.")

class DataAnalyst:
    def __init__(self):
        self.name = "Data Analyst"
    
    def analyze(self, metrics_df):
        print(f"\n[{self.name}] Starting metric analysis...")
        print("Okay, let's take a look at the data...")
        
        all_analyses = {}
        
        # Metrics we want to prioritize
        key_metrics = [
            "crash_rate",
            "api_latency_p95",
            "payment_success_rate",
            "support_tickets",
            "feature_adoption"
        ]
        
        for metric in key_metrics:
            if metric in metrics_df.columns:
                print(f"Let's analyze {metric}...")
                

                analysis = analyze_metric(metric, metrics_df)
                if analysis:
                    all_analyses[metric] = analysis
                    

                    if analysis.get("spike_detected"):
                        print(f"This is concerning. {metric} spiked massively on {analysis['spike_day']} . Up {analysis['change_percent']}% overall.")
                    else:
                        print(f"Looks like {metric} is trending {analysis['trend']} ({analysis['change_percent']}% change).")
            else:
                print(f"Skipping {metric} - column not found in dataset.")
                

        findings = self._summarize(all_analyses)
        
        print(f"\n[{self.name}] Analysis complete.")
        return findings

    def _summarize(self, analyses):
        print("\n  → Summarizing findings into a final report...")
        
        concern_level = "Low"
        issues = []
        recommendation = "Metrics are stable. Keep up the good work."
        
        # Check crash rate
        if "crash_rate" in analyses:
            if analyses["crash_rate"]["spike_detected"]:
                issues.append(f"Crash rate spiked on {analyses['crash_rate']['spike_day']}")
                concern_level = "Critical"
                
        # Check latency
        if "api_latency_p95" in analyses:
            if analyses["api_latency_p95"]["spike_detected"] or analyses["api_latency_p95"]["trend"] == "increasing":
                issues.append("API latency has degraded significantly")
                if concern_level == "Low":
                    concern_level = "High"

        # Check payments
        if "payment_success_rate" in analyses:
            if analyses["payment_success_rate"]["trend"] == "decreasing":
                issues.append("Payment success rate is dropping")
                concern_level = "Critical"
                
        if issues:
            findings_text = "Found critical issues during the launch window: " + " | ".join(issues) + "."
            recommendation = "We need engineering to prioritize the crash rate and api latency immediately. Marketing should pause ad spend until payment success is stable."
        else:
            findings_text = "Launch metrics look healthy across the board."
            
        return {
            "findings": findings_text,
            "concern_level": concern_level,
            "recommendation": recommendation
        }

# Example usage for direct execution testing
if __name__ == "__main__":
    pass
