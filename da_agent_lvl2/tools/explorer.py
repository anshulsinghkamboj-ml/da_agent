import pandas as pd
from io import StringIO
import sys

DATASET_PATH = "data/sales.csv"


def run_exploration():

    df = pd.read_csv(DATASET_PATH)

    old_stdout = sys.stdout
    sys.stdout = mystdout = StringIO()

    print("===== DATASET COLUMNS =====")
    print(df.columns.tolist())

    print("\n===== DATASET SHAPE =====")
    print(df.shape)

    print("\n===== DATA TYPES =====")
    print(df.dtypes)

    print("\n===== SAMPLE ROWS =====")
    print(df.head())

    print("\n===== NULL VALUES =====")
    print(df.isnull().sum())

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    categorical_cols = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    print("\n===== NUMERIC COLUMNS =====")
    print(numeric_cols)

    print("\n===== CATEGORICAL COLUMNS =====")
    print(categorical_cols)

    sys.stdout = old_stdout

    return mystdout.getvalue()