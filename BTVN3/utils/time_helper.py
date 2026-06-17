from datetime import datetime, timedelta

def calculate_eta(depart_str, duration_min):
    start_time = datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
    return start_time + timedelta(minutes=duration_min)