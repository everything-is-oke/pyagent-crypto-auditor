"""Cryptographic usage auditor that detects weak algorithms, improper key sizes, and insecure random number generation"""

from .core import CryptoAuditor

__all__ = ["CryptoAuditor"]
__version__ = "1.0.0"
