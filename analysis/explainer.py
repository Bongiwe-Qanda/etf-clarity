import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from db import get_connection


def fetch_clean_data(ticker):
    connection = get_connection()

    df = pd.read_sql(
        "SELECT * FROM etf_prices WHERE ticker = %s ORDER BY date",
        connection,
        params=(ticker,)
    )
    connection.close()
    return df


def explain_etf(ticker):
    clean_data = fetch_clean_data(ticker)
    latest_close = clean_data["close"].iloc[-1]

    # 1 year return: approximately 252 trading days back
    price_1y_ago = clean_data["close"].iloc[-252]
    return_1y = ((latest_close - price_1y_ago) / price_1y_ago) * 100

    # Annualised return over the whole history, using real dates
    start_date = clean_data["date"].iloc[0]
    end_date = clean_data["date"].iloc[-1]
    years = (end_date - start_date).days / 365.25
    cagr = ((latest_close / clean_data["close"].iloc[0]) ** (1 / years) - 1) * 100

    print(f"""
ETF: {ticker}
Current price: R{latest_close:,.2f} per unit
Last 12 months: {return_1y:.2f}%
Average yearly return over {years:.1f} years: {cagr:.2f}%

What this means:
If you had invested R10,000 in {ticker} {years:.1f} years ago,
it would be worth about R{10000 * (1 + cagr / 100) ** years:,.2f} today.
(Price return only, dividends not included.)
""")

    return {
        "ticker": ticker,
        "current_price": latest_close,
        "return_1y": return_1y,
        "cagr": cagr,
        "years": years
    }


if __name__ == "__main__":
    explain_etf("STX40.JO")