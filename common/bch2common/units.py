"""Bitcoin-Cash-II-Einheiten.

1 BCH2 = 100_000_000 Satoshi (BCH2 Core, consensus/amount.h: COIN = 100000000). Das sind 8 Dezimalstellen
(wie bei Bitcoin, anders als bei eCash mit 2). Alle Betraege im Pool sind ganze Zahlen in Satoshi (kleinste Einheit).
"""
from __future__ import annotations

COIN = 100_000_000
DECIMALS = 8


def format_bch2(units: int) -> str:
    """Satoshi -> BCH2-Text ohne Rundungsfehler, z. B. 312_500_000 -> '3.125'."""
    if not isinstance(units, int) or isinstance(units, bool):
        raise TypeError("units must be int")
    sign = "-" if units < 0 else ""
    whole, frac = divmod(abs(units), COIN)
    if frac == 0:
        return f"{sign}{whole}"
    return f"{sign}{whole}.{frac:0{DECIMALS}d}".rstrip("0")


def parse_bch2(text: str) -> int:
    """BCH2-Text -> Satoshi. Mehr als 8 Nachkommastellen sind ein Fehler."""
    t = text.strip()
    neg = t.startswith("-")
    if neg:
        t = t[1:]
    if not t or t.count(".") > 1 or not t.replace(".", "").isdigit():
        raise ValueError(f"invalid BCH2 amount: {text!r}")
    whole, _, frac = t.partition(".")
    if len(frac) > DECIMALS:
        raise ValueError(f"too many decimal places (max {DECIMALS})")
    value = int(whole or "0") * COIN + int((frac + "0" * DECIMALS)[:DECIMALS])
    return -value if neg else value
