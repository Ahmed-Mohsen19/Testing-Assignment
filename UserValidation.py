import re
from datetime import datetime

class UserValidation:
    @staticmethod
    def validate_email(email):
        if not email or not isinstance(email, str):
            return False
        if " " in email:
            return False
        pattern = r'^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$'
        return re.fullmatch(pattern, email, flags=re.IGNORECASE) is not None

    @staticmethod
    def validate_username(username):
        if not username or not isinstance(username, str):
            return False
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return re.fullmatch(pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone):
        if not phone or not isinstance(phone, str):
            return False
        if not phone.isdigit():
            return False
        
        if re.fullmatch(r'^(010|011|012|015)\d{8}$', phone):
            return True
        
        if re.fullmatch(r'^20(10|11|12|15)\d{8}$', phone):
            return True
        return False

    @staticmethod
    def validate_national_id(national_id):
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit():
            return False
        if len(national_id) != 14:
            return False
        try:
            century_code = national_id[0]
            if century_code not in ('2', '3'):
                return False
            yy = int(national_id[1:3])
            mm = int(national_id[3:5])
            dd = int(national_id[5:7])
            gov = int(national_id[7:9])

            year = 1900 + yy if century_code == '2' else 2000 + yy
            datetime(year, mm, dd)
            if not (1 <= gov <= 88):
                return False
        except:
            return False
        return True