import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_clean_data(file_path):
    # Load the CSV file
    df = pd.read_csv(file_path)

    # Drop unnecessary columns
    df = df.drop(columns=['index', 'Patient Id'], errors='ignore')

    # Drop duplicate rows (already done before, but keeping it to be safe)
    df = df.drop_duplicates()

    # Encode 'Level' column
    if 'Level' in df.columns:
        le = LabelEncoder()
        df['Level'] = le.fit_transform(df['Level'])

    return df
