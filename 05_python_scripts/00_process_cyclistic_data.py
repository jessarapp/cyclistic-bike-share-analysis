import glob
import os
import pandas as pd

# Point relative to '05_python_scripts' up one level and search ALL subfolders (**/*.csv)
raw_folder = "../01_raw_data/**/*.csv"
output_file = "../03_cleaned_exports/cyclistic_202512_202611_cleaned.csv"

# recursive=True searches inside every unzipped subfolder; excludes hidden Mac metadata files
all_csvs = glob.glob(raw_folder, recursive=True)
files = sorted([
    f
    for f in all_csvs
    if "__MACOSX" not in f and not os.path.basename(f).startswith("._")
])

print(f"Found {len(files)} files across subfolders in 01_raw_data:")
for f in files:
  print(f" - {os.path.relpath(f, '../01_raw_data')}")

if len(files) != 12:
  print(
      "\nWARNING: Expected 12 monthly files. Check 01_raw_data before"
      " proceeding."
  )

# 1. Verify Schema & Merge
base_cols = None
dfs = []
for f in files:
  temp_df = pd.read_csv(f)
  if base_cols is None:
    base_cols = list(temp_df.columns)
  elif list(temp_df.columns) != base_cols:
    print(f"Schema mismatch in {os.path.basename(f)}!")
  dfs.append(temp_df)

df = pd.concat(dfs, ignore_index=True)
initial_rows = len(df)
print(f"\n1. Initial merged rows: {initial_rows:,}")

# 2. Remove exact duplicate ride_id records
df = df.drop_duplicates(subset=["ride_id"])
after_dedup = len(df)
print(
    f"2. Removed {initial_rows - after_dedup:,} duplicate ride_ids. Remaining:"
    f" {after_dedup:,}"
)

# 3. Parse timestamps & drop missing core values
df["started_at"] = pd.to_datetime(df["started_at"], errors="coerce")
df["ended_at"] = pd.to_datetime(df["ended_at"], errors="coerce")
df = df.dropna(subset=["started_at", "ended_at", "member_casual", "rideable_type"])
after_null_dates = len(df)
print(
    f"3. Removed {after_dedup - after_null_dates:,} rows with missing dates or"
    f" core fields. Remaining: {after_null_dates:,}"
)

# 4. Standardize categorical strings
df["member_casual"] = df["member_casual"].str.strip().str.lower()
df["rideable_type"] = df["rideable_type"].str.strip().str.lower()

# 5. Engineer ride_length & filter anomalies (<= 60s or > 24h)
df["ride_length_sec"] = (df["ended_at"] - df["started_at"]).dt.total_seconds()
df["ride_length_min"] = (df["ride_length_sec"] / 60.0).round(2)

df = df[(df["ride_length_sec"] > 60) & (df["ride_length_sec"] <= 86400)]
after_duration = len(df)
print(
    f"4. Removed {after_null_dates - after_duration:,} anomalous trips (<= 1"
    f" min or > 24 hrs). Remaining: {after_duration:,}"
)

# 6. Engineer temporal features (1 = Sunday .. 7 = Saturday)
df["day_of_week_num"] = ((df["started_at"].dt.dayofweek + 1) % 7) + 1
df["day_of_week"] = df["started_at"].dt.day_name()
df["month"] = df["started_at"].dt.strftime("%Y-%m")
df["month_name"] = df["started_at"].dt.month_name()
df["hour_of_day"] = df["started_at"].dt.hour

# 7. Label missing station names (preserves valid on-street e-bike locks)
df["start_station_name"] = df["start_station_name"].fillna(
    "Unknown / On-Street Lock"
)
df["end_station_name"] = df["end_station_name"].fillna(
    "Unknown / On-Street Lock"
)

# 8. Export cleaned master file to 03_cleaned_exports
df.to_csv(output_file, index=False)
print(f"\nSUCCESS: Saved {len(df):,} clean rows to {output_file}")
