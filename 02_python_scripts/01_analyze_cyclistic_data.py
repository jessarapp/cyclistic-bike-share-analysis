import os
import pandas as pd

df = pd.read_csv(
    "../03_cleaned_exports/cyclistic_202512_202611_cleaned.csv",
    usecols=["month"],
)
print(df["month"].value_counts().sort_index())

# 1. Load only the columns needed for analysis (saves RAM and runs faster)
input_file = "../03_cleaned_exports/cyclistic_202512_202611_cleaned.csv"
export_dir = "../03_cleaned_exports/dashboard_summaries"
os.makedirs(export_dir, exist_ok=True)

cols_to_load = [
    "ride_id",
    "rideable_type",
    "ride_length_min",
    "day_of_week_num",
    "day_of_week",
    "month",
    "month_name",
    "hour_of_day",
    "start_station_name",
    "end_station_name",
    "start_lat",
    "start_lng",
    "member_casual",
]

print("Loading cleaned dataset...")
df = pd.read_csv(input_file, usecols=cols_to_load, dtype={"ride_id": "string"})

# Exclude the 9 late-November 2025 carryover rides so coverage is strictly Dec 2025 - Nov 2026
df = df[df["month"] >= "2025-12"]
print(f"Loaded {len(df):,} clean trips (2025-12 through 2026-11).\n")

# ---------------------------------------------------------
# STEP 1: Verify 12-Month Date Coverage (2025-12 to 2026-11)
# ---------------------------------------------------------
print("=== 1. MONTHLY DATE COVERAGE CHECK ===")
month_check = df["month"].value_counts().sort_index()
print(month_check)
print(f"Total distinct months: {len(month_check)}\n")

# ---------------------------------------------------------
# STEP 2: Overall Rider Comparison (Member vs. Casual)
# ---------------------------------------------------------
print("=== 2. OVERALL RIDER SUMMARY ===")
overall_summary = (
    df.groupby("member_casual")
    .agg(
        total_rides=("ride_id", "count"),
        mean_duration_min=("ride_length_min", "mean"),
        median_duration_min=("ride_length_min", "median"),
        max_duration_min=("ride_length_min", "max"),
    )
    .reset_index()
)
overall_summary["pct_of_total_rides"] = (
    overall_summary["total_rides"] / len(df) * 100
).round(2)
overall_summary["mean_duration_min"] = overall_summary[
    "mean_duration_min"
].round(2)
overall_summary["median_duration_min"] = overall_summary[
    "median_duration_min"
].round(2)

print(overall_summary.to_string(index=False))
overall_summary.to_csv(f"{export_dir}/01_overall_rider_summary.csv", index=False)
print()

# ---------------------------------------------------------
# STEP 3: Day of Week Patterns (1 = Sunday .. 7 = Saturday)
# ---------------------------------------------------------
print("=== 3. RIDES & DURATION BY DAY OF WEEK ===")
dow_summary = (
    df.groupby(["day_of_week_num", "day_of_week", "member_casual"])
    .agg(
        total_rides=("ride_id", "count"),
        mean_duration_min=("ride_length_min", "mean"),
        median_duration_min=("ride_length_min", "median"),
    )
    .reset_index()
    .sort_values(["day_of_week_num", "member_casual"])
)
dow_summary["mean_duration_min"] = dow_summary["mean_duration_min"].round(2)
dow_summary["median_duration_min"] = dow_summary["median_duration_min"].round(2)

print(dow_summary.to_string(index=False))
dow_summary.to_csv(f"{export_dir}/02_day_of_week_summary.csv", index=False)
print()

# ---------------------------------------------------------
# STEP 4: Monthly / Seasonal Trends
# ---------------------------------------------------------
print("=== 4. MONTHLY TRENDS ===")
monthly_summary = (
    df.groupby(["month", "month_name", "member_casual"])
    .agg(
        total_rides=("ride_id", "count"),
        mean_duration_min=("ride_length_min", "mean"),
        median_duration_min=("ride_length_min", "median"),
    )
    .reset_index()
    .sort_values(["month", "member_casual"])
)
monthly_summary["mean_duration_min"] = monthly_summary[
    "mean_duration_min"
].round(2)
monthly_summary["median_duration_min"] = monthly_summary[
    "median_duration_min"
].round(2)

print(monthly_summary.to_string(index=False))
monthly_summary.to_csv(f"{export_dir}/03_monthly_summary.csv", index=False)
print()

# ---------------------------------------------------------
# STEP 5: Hourly Distribution (Commute vs. Leisure Peaks)
# ---------------------------------------------------------
print("=== 5. HOURLY DISTRIBUTION ===")
hourly_summary = (
    df.groupby(["hour_of_day", "member_casual"])
    .agg(
        total_rides=("ride_id", "count"),
        mean_duration_min=("ride_length_min", "mean"),
        median_duration_min=("ride_length_min", "median"),
    )
    .reset_index()
    .sort_values(["hour_of_day", "member_casual"])
)
hourly_summary["mean_duration_min"] = hourly_summary["mean_duration_min"].round(
    2
)
hourly_summary["median_duration_min"] = hourly_summary[
    "median_duration_min"
].round(2)

print(hourly_summary.to_string(index=False))
hourly_summary.to_csv(f"{export_dir}/04_hourly_summary.csv", index=False)
print()

# ---------------------------------------------------------
# STEP 6: Bike Type Preference
# ---------------------------------------------------------
print("=== 6. BIKE TYPE PREFERENCE ===")
bike_summary = (
    df.groupby(["rideable_type", "member_casual"])
    .agg(
        total_rides=("ride_id", "count"),
        mean_duration_min=("ride_length_min", "mean"),
        median_duration_min=("ride_length_min", "median"),
    )
    .reset_index()
    .sort_values(["member_casual", "total_rides"], ascending=[True, False])
)
bike_summary["mean_duration_min"] = bike_summary["mean_duration_min"].round(2)
bike_summary["median_duration_min"] = bike_summary["median_duration_min"].round(
    2
)

print(bike_summary.to_string(index=False))
bike_summary.to_csv(f"{export_dir}/05_bike_type_summary.csv", index=False)
print()

# ---------------------------------------------------------
# STEP 7: Top 10 Start Stations per Rider Type (Excluding Unknowns)
# ---------------------------------------------------------
print("=== 7. TOP 10 START STATIONS (EXCLUDING ON-STREET LOCKS) ===")
known_stations = df[df["start_station_name"] != "Unknown / On-Street Lock"]

top_stations = (
    known_stations.groupby(["member_casual", "start_station_name"])
    .agg(
        total_rides=("ride_id", "count"),
        avg_lat=("start_lat", "mean"),
        avg_lng=("start_lng", "mean"),
    )
    .reset_index()
    .sort_values(["member_casual", "total_rides"], ascending=[True, False])
)

top_10_per_group = top_stations.groupby("member_casual").head(10)
print(top_10_per_group.to_string(index=False))
top_10_per_group.to_csv(
    f"{export_dir}/06_top_10_start_stations.csv", index=False
)

print(
    f"\nSUCCESS: All 6 dashboard summary CSVs saved to {export_dir}"
)
