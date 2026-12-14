# Cyclistic Bike-Share Usage Analysis: Converting Casual Riders into Annual Members

**Tools Used:** Python (Pandas), MySQL, Power BI  
**Dataset Scope:** 12 Months (December 2025 – November 2026) | **6,221,953 Clean Rides**
---
## Key Findings

- **Members drive volume, casual riders drive duration.** Members account for 64.78% of rides (~4.03M), but casual riders' trips are 48.3% longer (17.87 vs. 12.05 min).
- **Two different usage patterns.** Members ride mid-week with commuter peaks at 8 AM and 5 PM. Casual riders peak on weekends and between 12 PM and 6 PM, concentrated around lakefront trails, parks, and museums.
- **Strong seasonality.** Ridership climbs from March, peaks June to August, and falls after October. Members keep a steadier winter baseline.
- **Recommendation:** Market to casual riders around weekend and leisure use, not commuting. See [Phase 6](#phase-6-act) for the three proposed campaigns.

- **Members drive volume, casual riders drive duration.** Members account for 64.78% of rides (~4.03M), but casual riders' trips are 48.3% longer (17.87 vs. 12.05 min).
- **Two different usage patterns.** Members ride mid-week with commuter peaks at 8 AM and 5 PM. Casual riders peak on weekends and between 12 PM and 6 PM, concentrated around lakefront trails, parks, and museums.
- **Strong seasonality.** Ridership climbs from March, peaks June to August, and falls after October. Members keep a steadier winter baseline.
- **Recommendation:** Market to casual riders around weekend and leisure use, not commuting. See [Phase 6](#phase-6-act) for the three proposed campaigns.
---

## Executive Summary & Dashboard Preview

![Cyclistic Bike-Share Power BI Dashboard](05_visualization/01_Cyclistic_Visualization.png)

> *Interactive one-page Power BI executive dashboard comparing annual members and casual riders across volume, trip duration, weekly and hourly trends, seasonality, and Chicago station locations.*

---

## Repository Structure

```
cyclistic-bike-share-analysis/
├── 02_python_scripts/
│   ├── process_cyclistic_data.py        # Ingestion, cleaning & feature engineering
│   └── 01_analyze_cyclistic_data.py     # Exploratory analysis & summary CSV export
├── 03_sql_queries/               # MySQL schema definitions & analytical queries
├── 04_cleaned_exports/
│   └── dashboard_summaries/      # Aggregated summary CSVs powering Power BI
├── 05_visualization/             # Power BI dashboard export (PNG) [+ .pbix if included]
├── 06_documentation/             # [describe what's in this folder]
├── .gitignore                    # Excludes raw and full cleaned CSVs (>100 MB)
└── README.md
```

> Raw monthly CSVs (`01_raw_data/`) are not included because of file size. Download them from the Cyclistic’s historical trip data (https://divvy-tripdata.s3.amazonaws.com/index.html) and place them in `01_raw_data/` to reproduce the analysis.(Note: The datasets have a different name because Cyclistic is a fictional company. For the purposes of this case study, the datasets are appropriate and will enable you to answer the business questions. The data has been made available by Motivate International Inc. under this license.)
---

## Phase 1: Ask

### Business Problem
Cyclistic's finance analysts have concluded that **annual members are significantly more profitable than casual riders** (single-ride and full-day pass users). Rather than launching a broad marketing campaign to attract brand-new riders, the Director of Marketing wants to maximize growth by converting existing **casual riders into annual members**.

### Key Business Questions
1. How do annual members and casual riders use Cyclistic bikes differently across ride volume, trip duration, time of day, day of week, season, and station location?
2. Why would casual riders buy Cyclistic annual memberships?
3. How can Cyclistic use digital media and targeted promotions to influence casual riders to become members?

### Key Stakeholders
* **Lily Moreno:** Director of Marketing (project sponsor)
* **Cyclistic Marketing Analytics Team:** Data collection, cleaning, analysis, and visualization
* **Cyclistic Executive Team:** Final approval of marketing strategy and budget allocation

---

## Phase 2: Prepare

### Data Source & Organization
* **Source:** Historical trip data made publicly available by Motivate International Inc. under license (12 monthly CSV files spanning **December 2025 through November 2026**).
* **Schema & Structure:** Each monthly file contains 13 standardized columns: `ride_id`, `rideable_type`, `started_at`, `ended_at`, `start_station_name`, `start_station_id`, `end_station_name`, `end_station_id`, `start_lat`, `start_lng`, `end_lat`, `end_lng`, and `member_casual`.
* **Privacy & Integrity Check (ROCCC):** Data is reliable, original, comprehensive, current, and cited. Personally identifiable information (PII) such as rider names, credit card numbers, and home addresses is stripped prior to publication, preventing individual rider-level tracking across multiple trips.

---

## Phase 3: Process

### Data Cleaning & Feature Engineering Pipeline (Python & MySQL)
Because the combined 12-month dataset (~6.39M raw rows) exceeds Excel's 1,048,576-row limit, all ingestion, cleaning, and feature engineering were executed programmatically in **Python (Pandas)** and validated in **MySQL**:

1. **Schema Verification & Merging:** Audited column names and data types across all 12 monthly files (resolving a `202501`/`202601` vendor filename discrepancy and filtering 9 late-November 2025 boundary carryover rows) and concatenated them into a unified DataFrame.
2. **Deduplication & Null Handling:** Removed 35 duplicate `ride_id` entries, verified timestamp completeness (`started_at` and `ended_at`), and standardized missing station labels as `Unknown / On-Street Lock`.
3. **Feature Engineering:**
   * Calculated `ride_length_sec` and `ride_length_min = (ended_at - started_at) / 60`.
   * Extracted temporal dimensions: `month` (`YYYY-MM`), `month_name`, `day_of_week`, `day_of_week_num` (1 = Sunday to 7 = Saturday), and `hour_of_day` (0–23).
4. **Anomaly Filtering:** Excluded 164,329 anomalous trips—negative or false-start rides (`<= 60 seconds`) and extreme outliers (`> 24 hours`, representing unreturned or lost bikes).
5. **Final Dataset Output:** Retained **6,221,953 verified clean rides**, exported six compact summary tables (`03_cleaned_exports/dashboard_summaries/`) for Power BI, and loaded full tables into MySQL (`LOAD DATA LOCAL INFILE`) for relational querying.

---

## Phase 4: Analyze

### Summary of Key Analytical Findings

| Metric | Annual Members | Casual Riders | Key Takeaway |
| :--- | :--- | :--- | :--- |
| **Total Clean Rides** | **~4.03M (64.78%)** | **~2.19M (35.22%)** | Members drive nearly two-thirds of total trip volume. |
| **Average Ride Duration** | **12.05 min** | **17.87 min** | Casual trips are **48.3% longer** (+5.82 min) on average. |
| **Peak Days of Week** | **Tue – Thu** (~610K–660K/day) | **Sat – Sun** (~360K–460K/day) | Members commute mid-week; casual riders surge on weekends. |
| **Peak Hours of Day** | **8:00 AM & 5:00 PM** | **12:00 PM – 6:00 PM** (5 PM peak) | Bimodal work-commute spikes vs. single afternoon leisure wave. |
| **Top Geographic Zones** | Downtown Loop & transit hubs | Lakefront trails, parks & museums | Clear spatial split between utility commuting and recreation. |

* **Seasonality:** Ridership rises sharply from **March–May**, peaks in **June–August** (~340K+ casual rides/month and ~500K+ member rides/month), and tapers off after **October**. Annual members maintain a consistent baseline during colder winter months.

---

## Phase 5: Share

### Interactive Power BI Executive Dashboard
An interactive one-page **Power BI Executive Dashboard** (*Bike-Share Success*) was built to communicate findings to non-technical marketing stakeholders:
* **KPI Header & Global Slicer:** Displays **6.22M Total Clean Rides**, rider share (**35.22% Casual vs. 64.78% Member**), and average duration (**17.87 min vs. 12.05 min**), linked via a `Dim_Rider_Type` lookup table (`Category` slicer).
* **Weekly & Duration Comparison:** Side-by-side clustered column charts sorted chronologically (**Sunday → Saturday**) contrast weekday commuter volume against weekend casual duration spikes (~20–21 min).
* **Monthly & Hourly Trends:** Dual-line charts track seasonal growth (**Jan 2026 – Oct 2026**) and hourly demand curves (**0:00 – 23:00**).
* **Geospatial Station Map:** Color-coded station bubbles visually separate lakefront casual leisure hotspots (navy) from downtown member commuter stations (orange).

---

## Phase 6: Act

### Top Three Data-Driven Marketing Recommendations

#### 1. Launch a "Weekend & Leisure Pass" Bridge Membership Tier
* **Rationale:** Casual riders nearly match member volume on Saturdays (~460K rides) and Sundays (~360K rides) while riding ~20–21 minutes per trip. Pitching a Monday–Friday commuter pass misses their core motivation.
* **Action:** Introduce a lower-commitment **Weekend + Summer Annual Pass** (unlimited Friday–Sunday rides plus discounted weekday unlocks) and trigger an automated **$20 upgrade credit** via in-app notification immediately after a casual rider completes their **3rd weekend ride** within 30 days.

#### 2. Deploy Geo-Fenced Spring/Summer Campaigns at Top Lakefront Hotspots
* **Rationale:** Casual ridership grows 4x+ between winter lows and peak summer months (**May–August**) and concentrates heavily at lakefront parks and recreational trails.
* **Action:** Install QR-code signage at the **top 15 lakefront and park stations** and run geo-fenced mobile ads between **12:00 PM and 6:00 PM** from May 1 to August 31. Filter by local Chicago billing ZIP codes to target repeat local residents rather than one-time tourists.

#### 3. Introduce In-App "Ride-Savings Calculators" Highlighting 45-Minute Perks
* **Rationale:** Casual riders spend **48.3% more time per trip** (17.87 min vs. 12.05 min) and face per-minute overage friction on single-ride passes.
* **Action:** Display a personalized *"You would have saved $X this month as a Member"* prompt inside the Cyclistic app for casual riders logging 3+ rides in a rolling 30-day window, emphasizing **unlimited 45-minute rides** with zero overage fees.

## Limitations

- The public dataset contains **no rider identifiers, demographics, billing ZIP codes, or pricing data**, so casual riders cannot be tracked across trips or classified as local residents vs. tourists. The ZIP-code targeting in Recommendation 2 would require Cyclistic's internal customer data.
- Recommendations 1-3 (the $20 upgrade credit, the 3rd-weekend-ride trigger, and the savings calculator) are **proposals to test**, not conclusions from this data. The A/B pilot below is how they would be validated.
- Anomaly filtering (rides under 60 seconds or over 24 hours) removed 164,329 trips. Some of these may be legitimate short or long rides, so the average durations are slightly conditional on that choice.
- Results cover a single 12-month period (Dec 2025 - Nov 2026), so year-over-year trends can't be assessed.

### Next Steps & Measurement Plan
* **A/B Pilot (May 1 – June 30):** Test in-app upgrade prompts and $20 weekend-milestone credits across the top 15 lakefront stations against a control group of similar stations.
* **Success Metrics:** Track **30-day casual-to-member conversion rate**, **customer acquisition cost (CAC)**, and **6-month member retention rate** for weekend-converted cohorts.
