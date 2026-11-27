import pandas as pd


def load_sales_data(file_path):
    """Load sales data from a CSV file."""

    try:
        df = pd.read_csv(file_path)

        print("Sales data loaded successfully!")
        return df

    except FileNotFoundError:
        print("Error: CSV file not found.")
        return None

    except Exception as e:
        print("Error loading data:", e)
        return None