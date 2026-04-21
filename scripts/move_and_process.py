import os
import shutil
import pandas as pd
from datetime import datetime

# Base path
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW = os.path.join(BASE_DIR, "raw_data")
PROCESSED = os.path.join(BASE_DIR, "processed_data")
ARCHIVE = os.path.join(BASE_DIR, "archive")
LOG_FILE = os.path.join(BASE_DIR, "logs", "pipeline.log")

# Logging function
def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

# Main pipeline
def process_files():
    log("---- Pipeline Started ----")

    files = os.listdir(RAW)

    if not files:
        log("No files found in raw_data")

    for file in files:
        if file.endswith(".csv"):
            src = os.path.join(RAW, file)
            dest = os.path.join(PROCESSED, file)
            archive_dest = os.path.join(ARCHIVE, file)

            try:
                # Read data
                df = pd.read_csv(src)
                log(f"Read file: {file}")

                # Clean data
                df['nav'] = pd.to_numeric(df['nav'], errors='coerce')
                before = len(df)
                df = df.dropna(subset=['nav'])
                after = len(df)

                log(f"Cleaned {file}: removed {before - after} rows")

                # Save processed data
                df.to_csv(dest, index=False)
                log(f"Saved cleaned file to processed_data")

                # Move original file to archive
                shutil.move(src, archive_dest)
                log(f"Moved original file to archive")

            except Exception as e:
                log(f"Error processing {file}: {str(e)}")

    log("---- Pipeline Ended ----\n")

# Run
if __name__ == "__main__":
    process_files()