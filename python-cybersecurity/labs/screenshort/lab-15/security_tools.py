def is_valid_port(port):
    return isinstance(port, int) and 1 <= port <= 65535


def is_suspicious_login(failed_attempts, threshold=5):
    return failed_attempts >= threshold