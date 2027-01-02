"""Scans a website and prints its warning signs.

Usage: python src/scan.py example.com
"""
import sys
from urllib.parse import urlparse

from checks import honesty, link, payment, signup

# Each check has a find_signs(domain) function.
CHECKS = {
    "Link": link,
    "Sign-up": signup,
    "Payment": payment,
    "Honesty": honesty,
}


def get_domain(text):
    """Turns "https://www.example.com/shop" into "example.com"."""
    if "://" not in text:
        text = "https://" + text
    domain = urlparse(text).hostname or ""
    return domain.removeprefix("www.")


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python src/scan.py example.com")

    domain = get_domain(sys.argv[1])
    if "." not in domain:
        sys.exit("That doesn't look like a website link.")

    print(f"Scanning {domain}")
    for name, check in CHECKS.items():
        signs = check.find_signs(domain)
        if signs is None:
            print(f"  {name}: not built yet")
        elif not signs:
            print(f"  {name}: no warning signs found")
        else:
            for sign in signs:
                print(f"  {name}: {sign}")


if __name__ == "__main__":
    main()
