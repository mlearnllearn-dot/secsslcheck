import ssl
import socket
from datetime import datetime

def check_ssl(domain: str):
    context = ssl.create_default_context()

    with socket.create_connection((domain, 443), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname=domain) as ssock:
            cert = ssock.getpeercert()

    expiry = datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
    days_left = (expiry - datetime.utcnow()).days

    return {
        "domain": domain,
        "issuer": dict(x[0] for x in cert["issuer"]),
        "valid_from": cert["notBefore"],
        "valid_to": cert["notAfter"],
        "days_left": days_left,
        "expired": days_left < 0,
        "ssl_version": ssock.version(),
    }
