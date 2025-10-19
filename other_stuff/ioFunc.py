import pandas as pd

def get_data_from_csv(file_path, separator=";"):
    try:
        df = pd.read_csv(file_path, sep=separator)
        print("Loaded successfully")
        return df
    except Exception as e:
        print(f"Error loading file: {e}")

df = get_data_from_csv('Konovod_20250514.csv')

def save_csv_file(df, file_path):
    try:
        df.to_csv(file_path, index=False)
        print("File saved successfully.")
    except Exception as e:
        print(f"Error saving file: {e}")



    