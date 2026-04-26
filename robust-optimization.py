import pandas as pd
import numpy as np

# -----------------------------
# 1) Load the 60×20 scenario matrix (same cleaning as Task 3)
# -----------------------------
SCENARIO_FILE = "./Flow_CAB_10_student_810904023.csv"
LABELS_FILE   = "./task3_labels_all_rows.csv"

# Skip the descriptive first row, use the next row as header
df = pd.read_csv(SCENARIO_FILE, skiprows=1, header=0, encoding="latin-1")

# Drop scenario id column (first column), keep only the 20 demand columns
df = df.iloc[:, 1:]

# Convert all to numeric (safety)
df = df.apply(pd.to_numeric, errors="coerce")

# Optional safety: drop fully empty cols
df = df.dropna(axis=1, how="all")

print("Scenario matrix shape:", df.shape)  # should be (60, 20)

# -----------------------------
# 2) Load Task 3 labels (60 rows)
# -----------------------------
labels = pd.read_csv(LABELS_FILE)
print("Labels shape:", labels.shape)
print(labels.head())

# Basic sanity check: must align row-by-row
assert len(df) == len(labels) == 60, "Mismatch: scenarios and labels must both have 60 rows."

# -----------------------------
# 3) Attach labels to scenarios
# -----------------------------
df_labeled = df.copy()
df_labeled["is_noise"] = labels["is_noise"].astype(bool)
df_labeled["dbscan_label"] = labels["dbscan_label"].astype(int)

# KMeans cluster can appear as float; convert safely to Int (nullable)
df_labeled["kmeans_cluster"] = pd.to_numeric(labels["kmeans_cluster"], errors="coerce").astype("Int64")

print("\nNoise counts:")
print(df_labeled["is_noise"].value_counts(dropna=False))

# -----------------------------
# 4) Remove DBSCAN noise rows
# -----------------------------
df_clean = df_labeled[~df_labeled["is_noise"]].copy()

print("\nRows after noise removal:", len(df_clean))
print("Unique KMeans clusters kept:", sorted(df_clean["kmeans_cluster"].dropna().unique().tolist()))

# -----------------------------
# 5) Compute cluster-wise min/max per customer (the uncertainty boxes)
# -----------------------------
demand_cols = df.columns.tolist()  # the 20 customer columns

mins = df_clean.groupby("kmeans_cluster")[demand_cols].min()
maxs = df_clean.groupby("kmeans_cluster")[demand_cols].max()

print("\nmins shape:", mins.shape)  # (K, 20)
print("maxs shape:", maxs.shape)   # (K, 20)

# -----------------------------
# 6) Export results for your report
# -----------------------------
# Wide format (one row per cluster)
mins.to_csv("task4_cluster_mins.csv", index=True)
maxs.to_csv("task4_cluster_maxs.csv", index=True)

# Long format (one row per cluster-customer)
mins_long = mins.reset_index().melt(
    id_vars="kmeans_cluster", var_name="customer", value_name="d_min"
)
maxs_long = maxs.reset_index().melt(
    id_vars="kmeans_cluster", var_name="customer", value_name="d_max"
)

boxes_long = mins_long.merge(maxs_long, on=["kmeans_cluster", "customer"])
boxes_long = boxes_long.sort_values(["kmeans_cluster", "customer"])

# Sanity: min must be <= max
assert (boxes_long["d_min"] <= boxes_long["d_max"]).all(), "Found a case where d_min > d_max."

boxes_long.to_csv("task4_uncertainty_boxes_long.csv", index=False)

print("\nSaved:")
print("- task4_cluster_mins.csv")
print("- task4_cluster_maxs.csv")
print("- task4_uncertainty_boxes_long.csv")
