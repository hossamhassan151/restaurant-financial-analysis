from src.pnl_analysis import (
    calculate_pnl,
    analyze_branch_performance,
    calculate_kpis
)

from src.charts import (
    plot_net_profit_by_branch,
    plot_monthly_profit_trend,
    plot_net_margin_dot,
    plot_kpi_heatmap
)

pnl_df = calculate_pnl()
pnl_df.to_csv("data/pnl_summary.csv", index=False)

branch_performance, best_branch, worst_branch = analyze_branch_performance(pnl_df)

print("Best Branch:")
print(best_branch)

print("\nWorst Branch:")
print(worst_branch)

kpi_df = calculate_kpis(pnl_df)
kpi_df.to_csv("data/kpi_summary.csv", index=False)

plot_net_profit_by_branch(branch_performance)
plot_monthly_profit_trend(pnl_df)
plot_net_margin_dot(kpi_df)
plot_kpi_heatmap(kpi_df)
