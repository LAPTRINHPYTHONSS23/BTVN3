def check_duplicate_id(flight_id, flight_list):
    fid = flight_id.strip().upper()
    for f in flight_list:
        if f["flight_id"] == fid:
            return True
    return False