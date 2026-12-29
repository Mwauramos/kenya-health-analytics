# Kenya County Health Explorer · Water & sanitation

[Open the live dashboard](https://kenya-health-analytics-cwvysdra5syldcntwbnyry.streamlit.app) · [Download the estimates](kdhs.csv) · [Survey report](https://www.dhsprogram.com/pubs/pdf/FR380/FR380.pdf#page=607)

How often does access to a basic drinking water service coincide with having enough water? In Nairobi, 98.6% of usual residents had at least basic service and 63.1% reported sufficient drinking water. These are separate population percentages. The tables do not identify who had both.

Select an indicator and a county in the sidebar. The map uses fixed 20 percentage point intervals, with boundary values in the higher interval and 100% in the last interval. Orange identifies the focus county. Compare up to five counties with the published national result or download a county PDF and a national CSV.

## Evidence and limits

Kenya National Bureau of Statistics (KNBS) and ICF. Kenya Demographic and Health Survey 2022, Volume 1, chapter 16. Percentages describe usual residents. The county and national figures are transcribed from the tables, with county spellings standardised.

| Table | PDF page | Indicators |
|---|---:|---|
| 16.2C | 607 | At least basic, limited, unimproved and surface water |
| 16.4C | 611 | Sufficient drinking water in the last month |
| 16.7C | 615 | At least basic, limited, unimproved sanitation and open defecation |

The persons column is the survey base. The two service ladders each sum to approximately 100% after rounding. Sufficiency is a separate question. These point estimates cannot establish change over time, statistical significance or causes. No respondent records are included.

Simplified Kenya ADM1 geometry from [geoBoundaries](https://www.geoboundaries.org/) via the [facility atlas](https://github.com/Mwauramos/zenik-ai/blob/e15344f05070fa381cd5823da87311fbada3bd43/projects/kenya-facilities/counties.geojson), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Only names and geometry are retained. Display only.

## Reproduce

Use Python 3.12. Install dependencies with `python -m pip install -r requirements.txt`, run `python -m unittest` and launch `python -m streamlit run app.py`. To rebuild kdhs.csv, install Poppler and run `python rebuild.py FR380.pdf` with the linked publisher PDF. The script verifies the edition by SHA-256 and checks the survey bases across tables.

The [previous simulation](https://github.com/Mwauramos/kenya-health-analytics/tree/bb83c56dd3b01d6da5ea8fc3caac82e2c0ef2851) remains in history. It is unrelated to these observed indicators.
