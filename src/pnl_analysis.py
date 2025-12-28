import pandas as pd

def calculate_pnl () :

    orders_df = pd.read_csv("data/orders.csv")
    food_cost_df = pd.read_csv("data/food_cost.csv")
    expenses_df = pd.read_csv("data/expenses.csv")

    orders_df ["month"] = orders_df ["order_date"].str [:7]

    monthly_revenue = (

        orders_df.groupby(["month", "branch",])["amount"].sum().reset_index()
    )

    monthly_revenue.rename(columns={"amount": "revenue"}, inplace=True)

    pnl_df = pd.merge(
        monthly_revenue, food_cost_df, on = ["month", "branch"], how = "left")

    pnl_df = pd.merge(
    pnl_df, expenses_df, on=["month", "branch"], how = "left"
    )
    pnl_df["gross_profit"] = pnl_df["revenue"] - pnl_df["food_cost"]

    pnl_df["total_expenses"] = (
        pnl_df["rent"] +
        pnl_df["salaries"] +
        pnl_df["utilities"] +
        pnl_df["other_expenses"]
    )
    pnl_df["net_profit"] = pnl_df["gross_profit"] - pnl_df["total_expenses"]

    return pnl_df
def analyze_branch_performance(pnl_df):

    branch_performance = (
        pnl_df.groupby("branch")[["revenue","net_profit"]].sum().reset_index()
    )
    print(branch_performance)

    best_branch = branch_performance.loc[
        branch_performance["net_profit"].idxmax()
    ]

    worst_branch = branch_performance.loc[
        branch_performance["net_profit"].idxmin()
    ]

    return branch_performance , best_branch , worst_branch

def calculate_kpis(pnl_df):

    pnl_df["food_cost_pct"] = pnl_df["food_cost"] / pnl_df["revenue"]

    pnl_df["net_margin"] = pnl_df["net_profit"] / pnl_df["revenue"]

    kpi_summary = (
        pnl_df
        .groupby("branch")[["food_cost_pct", "net_margin"]]
        .mean()
        .reset_index()
    )
    return kpi_summary

