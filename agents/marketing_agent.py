import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from tools.sentiment_analyzer import analyze_feedback
except ImportError:
    print("Could not import analyze_feedback. Make sure the tools directory is in the path.")

class Marketing:
    def __init__(self):
        self.name = "Marketing"
        
    def analyze(self, feedback_list):
        print(f"\n[{self.name}] Analyzing user feedback...")
        
        if not feedback_list:
            print("No feedback found to analyze.")
            return {}
            
        sentiment = analyze_feedback(feedback_list)
        
        negative_count = sentiment.get('negative', 0)
        total_count = sentiment.get('total', 1) # default to 1 to avoid ZeroDivision
        negative_ratio = negative_count / total_count
        
        print(f"Okay, scanning reviews... {negative_count} negative comments out of {total_count} total.")
        
        top_complaint = None
        if sentiment.get('common_complaints'):
            top_complaint = sentiment['common_complaints'][0]
            mentions = sentiment['complaint_counts'][top_complaint]
            print(f"The top complaint by far is '{top_complaint}' ({mentions} mentions).")
        
        # Assess the mood and figure out a comms plan
        vibe = "Neutral"
        brand_risk = "Low"
        recommended_comms = "Keep quiet and let the good reviews roll in."
        
        if negative_ratio > 0.4:
            vibe = "Frustrated"
            brand_risk = "High"
            print(" Wow, users are seriously frustrated right now. This is definitely turning into an incident.")
            recommended_comms = "We should tweet an acknowledgment ASAP. Just say we know about the issues and are investigating. Silence is making it worse."
            
        elif negative_ratio > 0.2:
            vibe = "Annoyed"
            brand_risk = "Medium"
            print("Looks like some users are annoyed. We're picking up a bit of heat.")
            recommended_comms = "Draft some boilerplates for the support team so they can quickly reply to users with the same issue."
            
        else:
            vibe = "Happy"
            print("Actually, the vibe is pretty positive overall!")
            
        
        # Determine the platform pain points
        android_neg = sentiment.get('platform_breakdown', {}).get('Android', 0)
        ios_neg = sentiment.get('platform_breakdown', {}).get('iOS', 0)
        
        if android_neg > ios_neg + 5:
            print("  → It seems like Android users are complaining way more than iOS.")
            
        findings = {
            "vibe": vibe,
            "brand_risk": brand_risk,
            "top_complaint": top_complaint,
            "recommended_comms": recommended_comms
        }
        
        return findings

# Example execution check
if __name__ == "__main__":
    pass
