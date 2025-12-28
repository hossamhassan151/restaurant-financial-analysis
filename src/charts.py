import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

def plot_net_profit_by_branch (branch_performance):
    plt.figure(figsize=(14, 6))

    plt.bar(branch_performance["branch"], branch_performance["net_profit"], width=0.6
    )
    max_value = max(branch_performance["net_profit"])
    plt.ylim(0, max_value * 1.1)
    
    plt.title("Net Profit by Branch", fontsize=14)
    plt.xlabel("Branch", fontsize=12)
    plt.ylabel("Net Profit (EGP)", fontsize=12)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.gca().yaxis.set_major_formatter(
        mtick.StrMethodFormatter('{x:,.0f}')
    )
    plt.gca().yaxis.set_major_locator(
    mtick.MultipleLocator(500000)
    )
    plt.tight_layout()
    plt.show()

def plot_monthly_profit_trend(pnl_df):

    monthly_profit = (
        pnl_df
        .groupby("month")["net_profit"]
        .sum()
        .reset_index()
    )

    plt.figure(figsize=(12,5))

    plt.plot(monthly_profit["month"], monthly_profit["net_profit"])
    plt.xticks(rotation=45)
    plt.gca().yaxis.set_major_formatter(mtick.StrMethodFormatter('{x:,.0f}'))
    plt.title("Monthly Net Profit Trend")
    plt.grid(axis = "y", visible=0.3)
    plt.tight_layout()
    plt.show()

def plot_net_margin_dot(kpi_summary):
    plt.figure(figsize=(12, 6))
    plt.scatter(
        kpi_summary["net_margin"] * 100,
        kpi_summary["branch"],
        s=80
    )
    plt.xlabel("Net Margin (%)")
    plt.title("Net Margin by Branch")
    plt.gca().xaxis.set_major_formatter(
        mtick.PercentFormatter()
    )
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.show()

def plot_kpi_heatmap(kpi_summary):
    plt.figure(figsize=(10, 6))

    data = kpi_summary[["food_cost_pct", "net_margin"]].values

    plt.imshow(data, aspect="auto")

    plt.colorbar(label="Ratio")

    plt.xticks(
        ticks=[0, 1],
        labels=["Food Cost %", "Net Margin %"]
    )
    plt.yticks(
        ticks=range(len(kpi_summary)),
        labels=kpi_summary["branch"]
    )

    plt.title("KPI Heatmap by Branch")
    plt.tight_layout()
    plt.show()


