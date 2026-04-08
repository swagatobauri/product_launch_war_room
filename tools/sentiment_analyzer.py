import json
from textblob import TextBlob
from collections import Counter

def analyze_feedback(feedback_list):
    """
    Takes list of feedback dictionaries, returns sentiment summary.
    
    Calculate:
    - How many positive/neutral/negative
    - What words appear most in negative feedback (find common complaints)
    - Which platform has more complaints
    """
    total = len(feedback_list)
    positive = 0
    neutral = 0
    negative = 0
    

    stop_words = {"the", "is", "a", "an", "and", "or", "but", "in", "on", "at", 
                  "to", "for", "with", "of", "it", "my", "i", "when", "try", 
                  "app", "since", "why", "its", "so", "much", "very", "too", 
                  "this", "that", "from", "now", "just", "did", "are", "do", 
                  "does", "was", "then", "have", "has", "had", "not", "out",
                  "be", "am", "they", "we", "you", "your", "can", "cant", 
                  "what", "where", "who", "which", "how", "all", "any", "some", 
                  "pics", "photo", "photos", "picture", "pictures", "like", 
                  "cause", "still", "even", "than", "get", "getting", "got"}
                  
    all_negative_words = []
    platform_breakdown = {}
    
    for item in feedback_list:
        text = item.get("text", "")
        platform = item.get("platform", "Unknown")
        
        blob = TextBlob(text)
        score = blob.sentiment.polarity
        

        if score > 0.1:
            positive += 1
        elif score < -0.1:
            negative += 1
            

            platform_breakdown[platform] = platform_breakdown.get(platform, 0) + 1
            

            for word in blob.words:
                w = word.lower()
                if len(w) > 2 and w not in stop_words:
                    all_negative_words.append(w)
        else:
            neutral += 1
            

    word_counts = Counter(all_negative_words)
    top_complaints = word_counts.most_common(5) 
    
    common_complaints = [w for w, count in top_complaints]
    complaint_counts = {w: count for w, count in top_complaints}
    
    result = {
        "total": total,
        "positive": positive,
        "neutral": neutral,
        "negative": negative,
        "common_complaints": common_complaints,
        "complaint_counts": complaint_counts,
        "platform_breakdown": platform_breakdown
    }
    
    return result

# Simple dummy test if we run directly
# if __name__ == "__main__":
#     with open('../data/feedback.json', 'r') as f:
#         data = json.load(f)
#         print(json.dumps(analyze_feedback(data), indent=4))
