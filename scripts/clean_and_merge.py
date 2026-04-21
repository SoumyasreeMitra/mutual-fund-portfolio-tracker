import os
import pandas as pd
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW = os.path.join(BASE_DIR, "raw_data")
PROCESSED = os.path.join(BASE_DIR, "processed_data")
LOG_FILE = os.path.join(BASE_DIR, "logs", "pipeline.log")

def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

def clean_file(filepath):
    try:
        rows = []

        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(';')

                # We expect at least 6 columns
                if len(parts) >= 6:
                    scheme_code = parts[0]
                    scheme_name = parts[3]
                    nav = parts[4]
                    date = parts[5]

                    try:
                        nav_val = float(nav)
                        rows.append([scheme_code, scheme_name, nav_val, date])
                    except:
                        continue

        import pandas as pd
        df = pd.DataFrame(rows, columns=['scheme_code', 'scheme_name', 'nav', 'date'])

     

        df['date'] = pd.to_datetime(df['date'], errors='coerce', dayfirst=True)

        return df

    except Exception as e:
        print("ERROR:", e)
        return pd.DataFrame()

def process_all_files():
    log("---- Cleaning Started ----")

    all_dfs = []

    for file in os.listdir(RAW):
        if file.endswith(".txt"):
            path = os.path.join(RAW, file)
            df = clean_file(path)

            if not df.empty:
                all_dfs.append(df)
                log(f"Cleaned file: {file}")
        print("Processing file:", file)

    if all_dfs:
        final_df = pd.concat(all_dfs, ignore_index=True)

        # Save merged dataset
        output_file = os.path.join(PROCESSED, "nav_cleaned.csv")
        final_df.to_csv(output_file, index=False)

        log(f"Merged {len(all_dfs)} files into nav_cleaned.csv")
    else:
        log("No valid files to process")

    log("---- Cleaning Ended ----\n")
    

if __name__ == "__main__":
    process_all_files()