from lib.admin import *
import pytest

def test_old_enough():
    assert age_checker("1990-12-22") == "Access granted!"

def test_not_old_enough():
    assert age_checker("2011-01-01") == "Access denied: You are 15 years old, must be 16 to enter"

def test_empty_string():
    with pytest.raises(Exception) as e: 
        age_checker("") 
    result = str(e.value)
    assert result == "Exception: Must enter valid date in valid format (YYYY-MM-DD)"

def test_invalid_date():
    with pytest.raises(Exception) as e: 
        age_checker("2000-24-24") 
    result = str(e.value)
    assert result == "Exception: Must enter valid date in valid format (YYYY-MM-DD)"

def test_invalid_format():
    with pytest.raises(Exception) as e: 
        age_checker("01-01-1990") 
    result = str(e.value)
    assert result == "Exception: Must enter valid date in valid format (YYYY-MM-DD)"

def test_invalid_format_slash():
    with pytest.raises(Exception) as e: 
        age_checker("2000/12/01") 
    result = str(e.value)
    assert result == "Exception: Must enter valid date in valid format (YYYY-MM-DD)"