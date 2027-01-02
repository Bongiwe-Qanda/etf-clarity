# ETFClarity

ETFClarity is a data pipeline and analysis tool that makes
JSE-listed ETF investing understandable for ordinary South Africans.

Most investment platforms show you the numbers. ETFClarity explains
what they mean, in plain language, with real South African context.

## What it does
- Fetches historical ETF price data from the JSE and stores it in PostgreSQL
- Explains the current price, 12-month return and long-run average yearly return in plain English
- Models real scenarios: "If I invest R500/month for 5 years, what do I end up with?"
- Runs on a daily schedule so the data stays current

## Why it exists
Millions of South Africans have access to investment platforms like
EasyEquities but lack the financial background to confidently choose
between funds. ETFClarity bridges that gap.

## Pipeline Architecture
![ETFClarity Pipeline](docs/pipeline.png)

## Cloud Infrastructure (AWS)
- **S3:** raw ETF CSV files from each pipeline run, stored in the `etf-clarity-raw-data` bucket
- **RDS:** PostgreSQL database in Africa (Cape Town), `af-south-1`, with access restricted by security group
- **EC2:** runs the scheduler as a systemd service at 18:00 SAST, after the JSE closes, using an IAM role with no stored access keys

## Data notes
- Loads are idempotent: a unique constraint on (ticker, date) plus `ON CONFLICT DO NOTHING`
- Dates are stored in exchange-local time to avoid a UTC day shift
- Returns are price-only and do not include dividends

## Tech stack
- **Pipeline:** Python · pandas · yfinance · APScheduler
- **Database:** PostgreSQL on AWS RDS
- **Storage:** AWS S3 (boto3)
- **Compute:** AWS EC2 (systemd, IAM role)

## Setup
```bash
# Clone the repo
git clone https://github.com/Bongiwe-Qanda/etf-clarity.git
cd etf-clarity

# Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash

# Install dependencies
pip install -r requirements.txt

# Add your database and AWS settings
cp .env.example .env
# Edit .env with your PostgreSQL and S3 details

# Run the pipeline
python scheduler.py

# Launch the CLI
python cli.py
```

## What's next
- [ ] CloudWatch logging and monitoring
- [ ] SARB interest rate and inflation context
- [ ] ETF comparison: compare two funds side by side
- [ ] Baseline return-prediction experiment using historical ETF data
- [ ] NLP summaries: auto-generate plain English fund reports
- [ ] Web interface