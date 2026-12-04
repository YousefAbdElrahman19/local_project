import pandas as pd
import numpy as np

def transform_countries(df):
    # 1. Clean up "N/A" strings from the Extract phase and turn them into real NULLs (NaN)
    # Databases prefer actual NULLs over the text "N/A"
    df.replace("N/A", np.nan, inplace=True)
    
    # 2. Handle the Languages list (Your original logic, perfectly fine!)
    df["languages"] = df["languages"].apply(lambda x: ", ".join(x) if isinstance(x, list) else x)

    # 3. Cast Population to Integer
    # APIs sometimes send numbers as strings. We force it to numeric, and if it fails, make it NaN
    df["population"] = pd.to_numeric(df["population"], errors='coerce').astype('Int64') 
    # Note: 'Int64' (capital I) is a pandas nullable integer type, which allows NaN values!

    # 4. Handle empty strings for Code (e.g., Abkhazia)
    # If the code is an empty string, turn it into a real NULL
    df["code"] = df["code"].replace("", np.nan)

    # 5. Strip any accidental whitespace from text columns
    text_cols = ["name", "code", "capital", "currency", "languages"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
        # Re-apply NaN where the string was literally "nan" after stripping
        df[col] = df[col].replace("nan", np.nan)

    # 6. Drop completely empty rows if the API returned garbage data
    df.dropna(how='all', inplace=True)

    return df