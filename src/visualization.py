import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from src.config import GRAPH_DIR

sns.set_theme(style="whitegrid")


def save_chart(title, name, rotate=0):
    plt.title(title)
    if rotate:
        plt.xticks(rotation=rotate, ha="right")
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / name, dpi=150)
    plt.close()


def create_visualizations(df, summaries):
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 5))
    sns.barplot(data=summaries["region_revenue"], x="region", y="revenue")
    save_chart("Revenue by Region", "revenue_by_region.png")

    plt.figure(figsize=(9, 5))
    sns.barplot(data=summaries["category_revenue"], x="category", y="revenue")
    save_chart("Revenue by Category", "revenue_by_category.png", 25)

    plt.figure(figsize=(9, 5))
    sns.barplot(data=summaries["category_profit"], x="category", y="profit")
    save_chart("Profit by Category", "profit_by_category.png", 25)

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=summaries["monthly_revenue"], x="year_month", y="revenue", marker="o")
    save_chart("Monthly Revenue Trend", "monthly_revenue_trend.png", 45)

    plt.figure(figsize=(10, 5))
    sns.barplot(data=summaries["top_customers"], x="revenue", y="customer_name")
    save_chart("Top 10 Customers by Revenue", "top_customers.png")

    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x="discount", y="profit", hue="category", alpha=0.7)
    save_chart("Discount vs Profit", "discount_vs_profit.png")

    plt.figure(figsize=(9, 5))
    sns.histplot(data=df, x="revenue", bins=30, kde=True)
    save_chart("Revenue Distribution", "revenue_distribution.png")

    plt.figure(figsize=(10, 5))
    sns.boxplot(data=df, x="category", y="profit_margin_pct")
    save_chart("Profit Margin Distribution by Category", "profit_margin_boxplot.png", 25)

    numeric = df[["sales", "quantity", "discount", "profit", "profit_margin_pct"]].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(numeric, annot=True, cmap="coolwarm", fmt=".2f")
    save_chart("Numeric Feature Correlation Heatmap", "correlation_heatmap.png")

    plt.figure(figsize=(8, 5))
    sns.barplot(data=summaries["payment_method"], x="payment_method", y="order_rows")
    save_chart("Payment Method Usage", "payment_method_usage.png", 25)

    print(f"Graphs saved to: {GRAPH_DIR}")
