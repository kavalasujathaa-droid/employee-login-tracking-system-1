"""AI-assisted standalone examples based on the ELTS project description."""
from datetime import datetime, timedelta, time
from hashlib import pbkdf2_hmac
from hmac import compare_digest
from secrets import token_hex


def hash_password(password: str) -> str:
    salt = token_hex(16)
    digest = pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 1000000)
    return f"pbkdf2_sha256$1000000${salt}${digest.hex()}"


def verify_password(stored_hash: str, entered_password: str) -> bool:
    try:
        method, rounds, salt, digest = stored_hash.split("$")
        if method != "pbkdf2_sha256" or rounds != "1000000":
            return False
        actual = pbkdf2_hmac("sha256", entered_password.encode(), bytes.fromhex(salt), int(rounds))
        return compare_digest(actual, bytes.fromhex(digest))
    except (ValueError, TypeError):
        return False


def failed_login(attempts: int, now: datetime):
    """Call after verifying the account is not currently locked."""
    attempts += 1
    return attempts, now + timedelta(hours=1) if attempts >= 5 else None


def is_late(first_login: time, shift_start: time) -> bool:
    """Compare first successful daily login and shift in the same time zone."""
    return first_login > shift_start


def session_seconds(login: datetime, logout: datetime) -> int:
    return max(0, int((logout - login).total_seconds()))


def idle_timeout(last_activity: datetime, now: datetime) -> bool:
    return now - last_activity >= timedelta(minutes=30)


def can_view_report(role: str, own_department, target_department) -> bool:
    return role == 'admin' or (role == 'manager' and own_department is not None
                              and own_department == target_department)
