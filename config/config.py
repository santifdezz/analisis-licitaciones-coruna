"""
Configuration settings for the Tenders Coruña analysis project.
"""
import os
from pathlib import Path

# Base paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"
SCREENSHOTS_DIR = RESULTS_DIR / "screenshots"
DATABASE_DIR = PROJECT_ROOT / "database"
LOGS_DIR = PROJECT_ROOT / "logs"

# Data file paths
RAW_DATA_FILE = DATA_DIR / "raw_tenders_coruna.csv"
CLEAN_DATA_FILE = DATA_DIR / "tenders_coruna_clean.csv"
DATABASE_FILE = DATABASE_DIR / "tenders.db"

# Scraping configuration
SCRAPING_CONFIG = {
    "base_url": "https://www.contrataciondelestado.es",
    "wait_timeout": 10,
    "page_load_timeout": 15,  # Reduced from 30 to 15 seconds
    "num_parallel_drivers": 4,
    "max_retries": 3,
    "retry_delay": 2,
    "screenshot_enabled": True,
}

# Data cleaning configuration
CLEANING_CONFIG = {
    "numeric_columns": [
        "presupuesto_base_de_licitacion_sin_impuestos",
        "valor_estimado_del_contrato", 
        "importe_de_adjudicacion",
    ],
    "encoding": "utf-8",
    "csv_delimiter": ",",
    "drop_null_numeric": True,
}

# Database configuration
DATABASE_CONFIG = {
    "table_name": "tenders",
    "if_exists": "replace",  # 'append', 'replace', 'fail'
}

# Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file_enabled": True,
    "console_enabled": True,
}

# Create directories if they don't exist
def ensure_directories():
    """Create necessary directories if they don't exist."""
    for directory in [DATA_DIR, RESULTS_DIR, SCREENSHOTS_DIR, DATABASE_DIR, LOGS_DIR]:
        directory.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    ensure_directories()
    print("Configuration loaded successfully")
    print(f"Project root: {PROJECT_ROOT}")
    print(f"Data directory: {DATA_DIR}")
    print(f"Results directory: {RESULTS_DIR}")