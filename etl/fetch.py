import boto3
import yfinance as yf
import pandas as pd
from config.settings import HISTORY_PERIOD, AWS_BUCKET_NAME, AWS_REGION

s3_client = boto3.client('s3', region_name=AWS_REGION)


def save_to_s3(ticker, local_path):
    filename = f"{ticker}.csv"
    s3_client.upload_file(local_path, AWS_BUCKET_NAME, f"raw/{filename}")
    print(f"Uploaded {filename} to S3 bucket")


def fetch_etf_data(ticker):

    # ticker object
    etf = yf.Ticker(ticker)

    # get historical price data
    data = etf.history(period=HISTORY_PERIOD)

    local_path = f"data/raw/{ticker}.csv"
    data.to_csv(local_path)
    print(f"Fetched data for {ticker} saved to {local_path}")

    # save_to_s3(ticker, local_path)  # re-enable on EC2 once an IAM role is attached

    return data


def fetch_multiple_etf_data(tickers):

    tickers_list = []

    for ticker in tickers:
        tickers_list.append(fetch_etf_data(ticker))
    return tickers_list