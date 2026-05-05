import pandas as pd
from src.config import RAW_DATA_PATH


def load_raw_data(path=RAW_DATA_PATH):
    """
    Load raw steel industry energy consumption dataset.
    """
    df = pd.read_csv(path)
    return df


def inspect_data(df):
    """
    Return basic dataset information for initial understanding.
    """
    summary = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum().to_dict(),
        "duplicated_rows": df.duplicated().sum(),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict()
    }

    return summary


def save_data_schema(df, output_path):
    """
    Save dataset schema as CSV.
    """
    schema = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes.astype(str),
        "missing_values": df.isnull().sum().values,
        "unique_values": df.nunique().values
    })

    schema.to_csv(output_path, index=False)
    return schema