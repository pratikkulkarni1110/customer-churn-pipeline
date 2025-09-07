from pathlib import Path

BASE = Path('./data')
RAW_PATH = BASE / 'bronze'
SILVER_PATH = BASE / 'silver'
GOLD_PATH = BASE / 'gold'

TABLES = {
    'customers': str(SILVER_PATH / 'customers'),
    'transactions': str(SILVER_PATH / 'transactions'),
    'activity': str(SILVER_PATH / 'activity'),
    'churn_features': str(GOLD_PATH / 'churn_features'),
    'churn_predictions': str(GOLD_PATH / 'churn_predictions'),
}
