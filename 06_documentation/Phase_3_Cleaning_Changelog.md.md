Source Data Note: 

The official 202601-divvy-tripdata.zip archive from Motivate International Inc. extracts a CSV internally named 202501-divvy-tripdata.csv. Inspection of started at timestamps confirms the records inside belong to January 2026 (2026-01), representing a vendor filename typo rather than duplicate 2025 data.



|Cleaning Step|Action Taken|Rationale|Rows Removed|Rows Remaining|
|-|-|-|-|-|
|1. Merge|Combined 12 monthly CSVs (2025-12 to 2026-11)|Create unified 12-month dataset|0|6,386,317|
|2. Deduplication|Removed duplicate ride\_id entries|Ensure each trip is counted once|35|6,386,282|
|3. Null Removal|Checked started\_at, ended\_at, member\_casual, rideable\_type|Verify complete timestamps and core categories|0|<br />6,386,282<br />|
|4. Duration Filter|Excluded trips <= 60 sec or > 24 hrs (86,400 sec)|Remove false starts, dock redocks, and unreturned bikes|164,329|<br />6,221,953<br />|
|5. Imputation \& Features|Labeled null stations "Unknown / On-Street Lock"; engineered ride\_length\_min, day\_of\_week, month, hour\_of\_day|Preserve valid on-street e-bike locks and enable temporal analysis|0|<br />6,221,953<br />|



(Total rows removed: 164,364, or 2.57% of the raw dataset, leaving 97.43% valid trips.)





