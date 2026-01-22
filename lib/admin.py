from datetime import date, datetime
import math
required_age = 16

def age_checker(birth_date):
    try:
        dob = datetime.strptime(birth_date, "%Y-%m-%d").date()
        age = math.floor(((date.today() - dob).days)/365.25) 
    except ValueError:
        raise Exception("Exception: Must enter valid date in valid format (YYYY-MM-DD)")
    
    if age >= 16:
        return "Access granted!"
    else:
        return f"Access denied: You are {age} years old, must be 16 to enter"


