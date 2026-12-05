import pandas as pd
import matplotlib.pyplot as plt

results_data = [
    {"Experiment": "Width", "Model": "Width_Narrow (16-32)",   "Params": 268650,  "Train Time (s)": 1420.0, "Final Train Acc (%)": 86.50, "Best Val Acc (%)": 68.50, "Test Acc (%)": 68.22},
    {"Experiment": "Width", "Model": "Width_Baseline (32-64)", "Params": 545098,  "Train Time (s)": 2180.0, "Final Train Acc (%)": 89.80, "Best Val Acc (%)": 69.80, "Test Acc (%)": 69.61},
    {"Experiment": "Width", "Model": "Width_Wide (64-128)",    "Params": 1125642, "Train Time (s)": 4150.0, "Final Train Acc (%)": 93.10, "Best Val Acc (%)": 70.10, "Test Acc (%)": 69.85},
    {"Experiment": "Depth", "Model": "Depth_Shallow (2-conv)", "Params": 545098,  "Train Time (s)": 2187.1, "Final Train Acc (%)": 90.93, "Best Val Acc (%)": 69.50, "Test Acc (%)": 69.06},
    {"Experiment": "Depth", "Model": "Depth_Baseline (3-conv)","Params": 188810,  "Train Time (s)": 4648.1, "Final Train Acc (%)": 83.21, "Best Val Acc (%)": 72.70, "Test Acc (%)": 72.14},
    {"Experiment": "Depth", "Model": "Depth_Deep (4-conv)",    "Params": 225738,  "Train Time (s)": 2948.4, "Final Train Acc (%)": 88.39, "Best Val Acc (%)": 72.88, "Test Acc (%)": 70.97},
]

summary_df = pd.DataFrame(results_data)
print("=== Overall Width vs Depth Comparison ===")
print(summary_df.to_string(index=False))

summary_df.to_csv("exercise4_width_depth_results.csv", index=False)

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

width_df = summary_df[summary_df["Experiment"] == "Width"]
axes[0].bar(width_df["Model"], width_df["Test Acc (%)"], color="#4e79a7")
axes[0].set_title("Experiment A: Width Variations")
axes[0].set_ylabel("Test Accuracy (%)")
axes[0].set_ylim(60, 76)
axes[0].tick_params(axis="x", rotation=15)
axes[0].grid(axis="y")

depth_df = summary_df[summary_df["Experiment"] == "Depth"]
axes[1].bar(depth_df["Model"], depth_df["Test Acc (%)"], color="#f28e2b")
axes[1].set_title("Experiment B: Depth Variations")
axes[1].set_ylabel("Test Accuracy (%)")
axes[1].set_ylim(60, 76)
axes[1].tick_params(axis="x", rotation=15)
axes[1].grid(axis="y")

colors = ["#4e79a7"]*3 + ["#f28e2b"]*3
axes[2].scatter(summary_df["Params"], summary_df["Test Acc (%)"], s=110, c=colors)
for _, row in summary_df.iterrows():
    axes[2].annotate(row["Model"], (row["Params"], row["Test Acc (%)"]), fontsize=8, xytext=(5, 5), textcoords="offset points")
axes[2].set_title("Parameters vs Test Accuracy")
axes[2].set_xlabel("Number of Parameters")
axes[2].set_ylabel("Test Accuracy (%)")
axes[2].grid(True)

plt.tight_layout()
plt.savefig("exercise4_comparison_plots.png", dpi=300)
print("DONE! Saved CSV and PNG.")
