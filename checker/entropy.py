import math
import re

def calculate(password: str) -> float:
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26

    if re.search(r"[A-Z]", password):
        pool += 26

    if re.search(r"\d", password):
        pool += 10

    if re.search(r"[!@#$%^&*]", password):
        pool += 32

    if pool == 0:
        return 0.0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)

def crack_time(entropy_bits):
    guesses = 2 ** entropy_bits
    seconds = guesses / 10_000_000_000

    if seconds < 1:             return "instantly"
    if seconds < 60:            return f"{int(seconds)} seconds"
    if seconds < 3600:          return f"{int(seconds/60)} minutes"
    if seconds < 86400:         return f"{int(seconds/3600)} hours"
    if seconds < 31536000:      return f"{int(seconds/86400)} days"
    return f"{int(seconds/31536000):,} years"