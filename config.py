from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

OPENING_FILE = BASE_DIR / "opening_stock.csv"
TRANSACTION_FILE = BASE_DIR / "transactions.csv"
PHYSICAL_FILE = BASE_DIR / "physical_stock.csv"

OUTPUT_DIR = BASE_DIR / "output"
REPORT_FILE = OUTPUT_DIR / "inventory_mismatch_report.txt"

LOG_FILE = BASE_DIR / "application.log"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MIN_UNUSUAL_CONSUMPTION = 10
UNUSUAL_MULTIPLIER = 2