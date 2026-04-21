import os
import pandas as pd
from utils.logger import log
from utils.parser import parse_nav_file
from utils.cleaner import clean_data

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW = os.path.join(BASE_DIR, "raw_data")
PROCESSED = os.path.join(BASE_DIR, "processed_data")

def run_pipeline():
    log("---- Pipeline Started ----")

    all_data = []

    files = os.listdir(RAW)
    print("Files found:", files)

    for file in files:
        if file.endswith(".txt"):
            filepath = os.path.join(RAW, file)

            rows = parse_nav_file(filepath)
            print(f"{file} → rows extracted:", len(rows))

            df = clean_data(rows)

            if not df.empty:
                all_data.append(df)
                log(f"Processed {file}")

    if all_data:
        final_df = pd.concat(all_data, ignore_index=True)

        output_path = os.path.join(PROCESSED, "nav_cleaned.csv")
        final_df.to_csv(output_path, index=False)

        log("Saved merged dataset")
        print("✅ Data saved successfully")

    else:
        log("No valid data found")
        print("❌ No data processed")

    log("---- Pipeline Ended ----\n")

if __name__ == "__main__":
    run_pipeline()