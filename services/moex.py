import requests
from typing import Optional, List, Dict

MOEX_BASE = "https://iss.moex.com/iss"


def fetch_stock_price(ticker: str) -> Optional[float]:
    try:
        # Latest market data for a security
        url = f"{MOEX_BASE}/engines/stock/markets/shares/securities/{ticker}.json"
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        marketdata = data.get("marketdata", {}).get("data", [])
        columns = data.get("marketdata", {}).get("columns", [])
        if not marketdata:
            return None
        # Try LAST or LCURRENTPRICE
        col_index = None
        for preferred in ("LAST", "LCURRENTPRICE", "MARKETPRICE"):
            if preferred in columns:
                col_index = columns.index(preferred)
                break
        if col_index is None:
            return None
        last_row = marketdata[0]
        value = last_row[col_index]
        if value is None:
            return None
        return float(value)
    except Exception:
        return None


def fetch_russian_stocks() -> List[Dict[str, str]]:
    # Approximate list of MOEX T+ shares
    url = f"{MOEX_BASE}/engines/stock/markets/shares/boards/TQBR/securities.json?iss.only=securities&securities.columns=SECID,SHORTNAME"
    resp = requests.get(url, timeout=12)
    resp.raise_for_status()
    j = resp.json()
    rows = j.get("securities", {}).get("data", [])
    cols = j.get("securities", {}).get("columns", [])
    secid_idx = cols.index("SECID")
    name_idx = cols.index("SHORTNAME")
    return [{"ticker": r[secid_idx], "name": r[name_idx]} for r in rows if r[secid_idx]]
