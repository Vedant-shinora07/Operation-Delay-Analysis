import pandas as pd


def load_dataset(file_path):
    """Load a CSV dataset."""

    try:
        df = pd.read_csv(file_path)
        print("Dataset loaded successfully!")
        print("Dataset shape:", df.shape)
        return df

    except FileNotFoundError:
        print("Error: Dataset file not found.")
        return None


def validate_dataset(df):
    """Check basic dataset quality."""

    if df is None:
        print("Dataset is empty.")
        return

    print("Rows and columns:", df.shape)
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nMissing values:")
    print(df.isnull().sum().sum())

    print("\nColumn data types:")
    print(df.dtypes)