def check_missing_values(df):
    return df.isnull().sum()


def check_duplicates(df):
    return df.duplicated().sum()


def clean_data(df):
    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Round Total to 2 decimal places
    df["Total"] = df["Total"].round(2)

    return df