import pandas as pd

def analyze_metric(metric_name, data_df):
    """
    Takes a metric name and pandas DataFrame, returns trend analysis.
    
    Should calculate:
    - Is it going up, down, or stable?
    - What's the percentage change from start to end?
    - Are there any sudden spikes (3x or more in one day)?
    
    Return a simple dictionary with results.
    """
    print(f"Analyzing metric: {metric_name}")
    
    # Make sure the metric exists
    if metric_name not in data_df.columns:
        print(f"{metric_name} is not a valid column in the dataset.")
        return None
        
    start_val = float(data_df[metric_name].iloc[0])
    end_val = float(data_df[metric_name].iloc[-1])
    peak_val = float(data_df[metric_name].max())
    
    print(f"Start: {start_val}, End: {end_val}, Peak: {peak_val}")
    
    # Calculate basic trend
    if end_val > start_val:
        trend = "increasing"
    elif end_val < start_val:
        trend = "decreasing"
    else:
        trend = "stable"
        

    change_percent = 0.0
    if start_val != 0:
        change_percent = ((end_val - start_val) / start_val) * 100
        
    change_percent = round(change_percent, 2)
    print(f"Overall Trend: {trend} ({change_percent}% change)")
    

    spike_detected = False
    spike_day = None
    

    date_col = 'date' if 'date' in data_df.columns else data_df.columns[0]

    for i in range(1, len(data_df)):
        prev_val = float(data_df[metric_name].iloc[i-1])
        curr_val = float(data_df[metric_name].iloc[i])
        
        if prev_val > 0:
            if (curr_val / prev_val) >= 3.0:
                spike_detected = True
                spike_day = str(data_df[date_col].iloc[i])
                print(f"SPIKE DETECTED on {spike_day}! Jumped from {prev_val} to {curr_val}")
                break 

    # Package up the final result
    result = {
        "metric": metric_name,
        "trend": trend,
        "change_percent": change_percent,
        "spike_detected": spike_detected,
        "spike_day": spike_day,
        "values": {
            "start": round(start_val, 2),
            "end": round(end_val, 2),
            "peak": round(peak_val, 2)
        }
    }
    
    print("Analysis complete.\n")
    return result

# Example dummy usage:
# df = pd.read_csv('../data/metrics.csv')
# print(analyze_metric('crash_rate', df))
