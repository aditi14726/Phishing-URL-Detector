import re
import socket
import whois
import tldextract
import dns.resolver
from datetime import datetime
from urllib.parse import urlparse

class FeatureExtractor:
    def __init__(self, url):
        self.url = url
        self.parsed = urlparse(url)
        self.domain = self._get_domain()

    def _get_domain(self):
        ext = tldextract.extract(self.url)
        return f"{ext.domain}.{ext.suffix}"

    # --- Lexical Features ---
    def url_length(self):
        return len(self.url)

    def has_ip_address(self):
        try:
            socket.inet_aton(self.parsed.netloc)
            return 1
        except:
            return 0

    def has_at_symbol(self):
        return 1 if "@" in self.url else 0

    def has_double_slash(self):
        return 1 if "//" in self.url[7:] else 0

    def subdomain_count(self):
        ext = tldextract.extract(self.url)
        return len(ext.subdomain.split(".")) if ext.subdomain else 0

    def has_hyphen_in_domain(self):
        ext = tldextract.extract(self.url)
        return 1 if "-" in ext.domain else 0

    def digit_ratio(self):
        digits = sum(c.isdigit() for c in self.url)
        return round(digits / len(self.url), 3)

    def special_char_count(self):
        return len(re.findall(r'[!$%^&*(),?":{}|<>]', self.url))

    def url_entropy(self):
        import math
        prob = [self.url.count(c) / len(self.url) for c in set(self.url)]
        return round(-sum(p * math.log2(p) for p in prob), 3)

    def is_shortened(self):
        shorteners = ["bit.ly", "tinyurl", "goo.gl", "ow.ly", "t.co", "shorte.st"]
        return 1 if any(s in self.url for s in shorteners) else 0

    # --- Host-based Features ---
    def domain_age_days(self):
        try:
            w = whois.whois(self.domain)
            created = w.creation_date
            if isinstance(created, list):
                created = created[0]
            return (datetime.now() - created).days
        except:
            return -1

    def has_mx_record(self):
        try:
            dns.resolver.resolve(self.domain, "MX")
            return 1
        except:
            return 0

    def has_a_record(self):
        try:
            dns.resolver.resolve(self.domain, "A")
            return 1
        except:
            return 0

    # --- Extract All ---
    def extract_all(self):
        return {
            "url_length": self.url_length(),
            "has_ip_address": self.has_ip_address(),
            "has_at_symbol": self.has_at_symbol(),
            "has_double_slash": self.has_double_slash(),
            "subdomain_count": self.subdomain_count(),
            "has_hyphen_in_domain": self.has_hyphen_in_domain(),
            "digit_ratio": self.digit_ratio(),
            "special_char_count": self.special_char_count(),
            "url_entropy": self.url_entropy(),
            "is_shortened": self.is_shortened(),
            "domain_age_days": self.domain_age_days(),
            "has_mx_record": self.has_mx_record(),
            "has_a_record": self.has_a_record(),
        }