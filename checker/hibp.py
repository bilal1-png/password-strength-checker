import hashlib, requests

def check_pwned(password: str) -> int:
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]

    res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    hashes = (line.split(":") for line in res.text.splitlines())

    for h, count in hashes:
        if h == suffix:
            return int(count)   # number of times seen in breaches
    return 0