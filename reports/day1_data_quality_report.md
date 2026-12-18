\# BlueStock Fintech – Day 1 Data Quality Report



\## 1. Project Overview

The objective of Day 1 was to ingest mutual fund datasets, explore their structure, identify data-quality issues, and fetch live NAV data using the MFAPI service.



\## 2. Dataset Summary



| Dataset | Rows | Columns |

|---|---:|---:|

| Investor Transactions | 32,778 | 13 |

| Portfolio Holdings | 322 | 8 |

| Benchmark Indices | 8,050 | 3 |

| Fund Master | 40 | 15 |

| NAV History | 46,000 | 3 |

| AUM by Fund House | 90 | 5 |

| Monthly SIP Inflows | 48 | 6 |

| Category Inflows | 144 | 3 |

| Industry Folio Count | 21 | 6 |

| Scheme Performance | 40 | 19 |



\## 3. Data Quality Findings



\- Duplicate rows: 0 across all 10 datasets.

\- Missing values: 12 in `yoy\_growth\_pct` of monthly SIP inflows.

\- Empty columns: None.

\- Fund houses identified: 10.

\- Categories identified: 2.

\- Sub-categories identified: 12.

\- Risk grades identified: 5.



\## 4. AMFI Code Validation



\- Unique codes in fund\_master: 40.

\- Unique codes in nav\_history: 40.

\- Missing codes in the internal dataset comparison: 0.



Note: Internal dataset consistency does not guarantee that every code maps to the expected scheme in the external MFAPI service.



\## 5. Live NAV Fetching



Successfully fetched NAV data for six mutual funds using verified MFAPI scheme codes.



\- Total successful downloads: 6.

\- Failed downloads: 0.

\- Total NAV records fetched: 25,963.



\## 6. Scheme Code Reconciliation



The original fund master codes did not consistently match the expected scheme names in the live MFAPI service.



Verified scheme-code mappings are documented in `scheme\_code\_reconciliation.csv`.



The original fund master dataset was preserved without modification.



\## 7. Conclusion



Day 1 data ingestion, dataset exploration, data-quality checks, scheme-code verification, and live NAV fetching were completed successfully.



All six live NAV datasets were saved as CSV files in the raw data directory.

