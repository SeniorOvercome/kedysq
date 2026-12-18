# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Market Data Reliability & Acceleration Platform (MDRAP).

Institutional market-data infrastructure for converting noisy, delayed,
duplicated, inconsistent market data from multiple sources into a fast,
validated, canonical real-time data stream.
"""

from __future__ import annotations

from mdrap.client import Client, MDRAPClient, MarketEvent
from mdrap.models import CanonicalEvent, EventType, QualityStatus, Reason, deprecated
from mdrap._version import __version__
from mdrap import Engine

__stability__ = "stable"

__all__ = [
    "__stability__",
    "__version__",
    "Client",
    "MDRAPClient",
    "MarketEvent",
    "CanonicalEvent",
    "EventType",
    "QualityStatus",
    "Reason",
    "deprecated",
    "Engine",
]
