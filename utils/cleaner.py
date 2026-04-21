import pandas as pd

def clean_data(rows):
    df = pd.DataFrame(rows, columns=['scheme_code', 'scheme_name', 'nav', 'date'])

    # Convert date
    df['date'] = pd.to_datetime(df['date'], errors='coerce', dayfirst=True)

    # Drop invalid dates
    df = df.dropna(subset=['date'])

    return df