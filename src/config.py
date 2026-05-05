from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_RAW_DIR = BASE_DIR / "data" / "raw"
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"

OUTPUTS_DIR = BASE_DIR / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"
CSV_OUTPUTS_DIR = OUTPUTS_DIR / "csv"
REPORTS_DIR = OUTPUTS_DIR / "reports"

RAW_DATA_PATH = DATA_RAW_DIR / "Steel_industry_data.csv"

TARGET_COLUMN = "Usage_kWh"