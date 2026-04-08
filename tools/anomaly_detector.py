import numpy as np

def find_anomalies(values, threshold=2.5):
    """
    Takes a list of metric values, finds days that are unusually high/low.
    
    Use simple standard deviation check:
    - Calculate mean and std dev
    - Any value more than `threshold` std devs away = anomaly
    """
    if not values or len(values) < 2:
        return []
        
    mean = np.mean(values)
    std_dev = np.std(values)
    
    anomalies = []
    

    if std_dev == 0.0:
        return anomalies
        
    for index, value in enumerate(values):
        deviation = abs(value - mean) / std_dev
        
        if deviation > threshold:
            is_high = value > mean
            
            anomalies.append({
                "day_index": index,
                "value": round(float(value), 3),
                "deviation": round(float(deviation), 2),
                "is_high": bool(is_high)
            })
            
    return anomalies

# Example manual test:
# sample_metrics = [0.55, 0.60, 0.58, 2.15, 1.85, 1.70, 1.55, 1.30, 1.10, 0.95]
# anomalies = find_anomalies(sample_metrics)
# print(anomalies)
