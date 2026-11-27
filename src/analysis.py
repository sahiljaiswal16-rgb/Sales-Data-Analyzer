import pandas as pd
def calculate_total_revenue(df):
    return round(df["Total"].sum(), 2)


def calculate_total_quantity(df):
    return int(df["Quantity"].sum())


def get_category_revenue(df):
    return df.groupby("Product line")["Total"].sum().sort_values(
        ascending=False
    )


def get_top_category(df):
    category_sales = get_category_revenue(df)
    return category_sales.idxmax()


def get_city_revenue(df):
    return df.groupby("City")["Total"].sum().sort_values(
        ascending=False
    )


def get_monthly_revenue(df):
    df = df.copy()
    df["Date"] = pd.to_datetime(df["Date"])

    monthly_sales = df.groupby(
        df["Date"].dt.to_period("M")
    )["Total"].sum()

    return monthly_sales.sort_index()


def calculate_average_sales(df):
    return round(df["Total"].mean(), 2)
def get_payment_analysis(df):
    return df.groupby("Payment").agg(
        Transactions=("Invoice ID", "count"),
        Total_Revenue=("Total", "sum")
    ).sort_values(by="Total_Revenue", ascending=False)

def get_branch_revenue(df):
    return df.groupby("Branch")["Total"].sum().sort_values(
        ascending=False
    )