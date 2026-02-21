import pandas as pd

# Load dataset
schools = pd.read_csv("schools.csv")

# -------------------------------------------------------------
# 1. Best math-performing schools (≥ 640)
# -------------------------------------------------------------
best_math_schools = (
    schools[schools["average_math"] >= 640][["school_name", "average_math"]]
    .sort_values("average_math", ascending=False)
    .reset_index(drop=True)
)

# -------------------------------------------------------------
# 2. Compute total SAT score per school and find top 10
# -------------------------------------------------------------
schools["total_SAT"] = (
    schools["average_math"]
    + schools["average_reading"]
    + schools["average_writing"]
)

top_10_schools = (
    schools.sort_values("total_SAT", ascending=False)[["school_name", "total_SAT"]]
    .head(10)
    .reset_index(drop=True)
)

# -------------------------------------------------------------
# 3. Borough statistics and finding largest standard deviation
# -------------------------------------------------------------
borough_stats = (
    schools.groupby("borough")["total_SAT"]
    .agg(["count", "mean", "std"])
    .round(2)
)

largest_std_dev = (
    borough_stats[borough_stats["std"] == borough_stats["std"].max()]
    .rename(
        columns={
            "count": "num_schools",
            "mean": "average_SAT",
            "std": "std_SAT"
        }
    )
    .reset_index()
)

# -------------------------------------------------------------
# PRINT ALL OUTPUTS
# -------------------------------------------------------------
print("\n=== Best Math Schools (≥ 640) ===")
print(best_math_schools)

print("\n=== Top 10 Schools by Total SAT ===")
print(top_10_schools)

print("\n=== Borough With Largest SAT Std Dev ===")
print(largest_std_dev)

# -------------------------------------------------------------
# SAVE OUTPUT FILES
# -------------------------------------------------------------
best_math_schools.to_csv("best_math_schools.csv", index=False)
top_10_schools.to_csv("top_10_schools.csv", index=False)
largest_std_dev.to_csv("largest_std_dev.csv", index=False)

print("\nCSV files created:")
print(" - best_math_schools.csv")
print(" - top_10_schools.csv")
print(" - top_10_schools.csv")
print(" - largest_std_dev.csv")
