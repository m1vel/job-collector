from datetime import datetime

def get_time() -> str:
    #This function helps get new time for database
    new_time = datetime.now().isoformat(sep=" ", timespec="seconds")
    return new_time