from src.data_loader import load_sales_data
from src.analysis import (
    calculate_total_revenue,
    calculate_total_quantity,
    get_category_revenue,
    get_top_category,
    get_city_revenue,
    get_monthly_revenue,
    calculate_average_sales,
    get_payment_analysis,
    get_branch_revenue
)
from src.data_cleaning import (
    check_missing_values,
    check_duplicates,
    clean_data
)


def main():

    # Load dataset
    df = load_sales_data("data/sales.csv")

    if df is None:
        return

    print("\n===== DATASET INFORMATION =====")
    print("Total Records:", len(df))

    # Check data quality
    print("\n===== DATA QUALITY CHECK =====")
    print("Missing Values:")
    print(check_missing_values(df))

    print("Duplicate Records:", check_duplicates(df))

    # Clean data
    df = clean_data(df)

    # Sales summary
    print("\n===== SALES SUMMARY =====")
    print("Total Revenue: ₹", calculate_total_revenue(df))
    print("Total Quantity Sold:", calculate_total_quantity(df))

    print("Average Transaction Value: ₹", calculate_average_sales(df))
     # Category analysis
    print("\n===== REVENUE BY CATEGORY =====")
    category_revenue = get_category_revenue(df)
    print(category_revenue)

    print("\nBest Category:", get_top_category(df))

    # City analysis
    print("\n===== REVENUE BY CITY =====")
    city_revenue = get_city_revenue(df)
    print(city_revenue)
       # Payment analysis
    print("\n===== PAYMENT METHOD ANALYSIS =====")
    payment_analysis = get_payment_analysis(df)
    print(payment_analysis)
    # Branch analysis
    print("\n===== BRANCH PERFORMANCE =====")
    branch_revenue = get_branch_revenue(df)
    print(branch_revenue)
    branch_revenue.to_csv("outputs/branch_analysis.csv")
    
    # Export payment analysis
    payment_analysis.to_csv("outputs/payment_analysis.csv")
    
    # Monthly analysis
    print("\n===== MONTHLY SALES =====")
    monthly_revenue = get_monthly_revenue(df)
    print(monthly_revenue)

    # Export analysis reports
    category_revenue.to_csv("outputs/category_sales.csv")
    city_revenue.to_csv("outputs/city_sales.csv")
    monthly_revenue.to_csv("outputs/monthly_sales.csv")

    # Export top 5 transactions
    top_sales = df.nlargest(5, "Total")
    top_sales.to_csv("outputs/top_5_sales.csv", index=False)

    # Export sales summary
    with open("outputs/sales_summary.txt", "w") as file:
        file.write("SALES ANALYSIS SUMMARY\n")
        file.write("======================\n")
        file.write(f"Total Records: {len(df)}\n")
        file.write(f"Total Revenue: {calculate_total_revenue(df)}\n")
        file.write(f"Total Quantity: {calculate_total_quantity(df)}\n")
        file.write(f"Best Category: {get_top_category(df)}\n")

    print("\nAll analysis reports exported successfully!")

    # Export cleaned data
    df.to_csv("outputs/cleaned_sales.csv", index=False)


if __name__ == "__main__":
    main()