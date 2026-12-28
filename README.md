# Kenya County Health Explorer

[Open dashboard](https://kenya-health-analytics-cwvysdra5syldcntwbnyry.streamlit.app) · [Boundary file](kenya-counties.geojson)

Educational simulation. All values are generated, including the indicators and populations. County names and geometry supply context. No observed disease levels or resource needs can be inferred.

The map, ranking, table and downloads share one disease-year slice of 47 simulated counts. Select any of six series from 2015 through 2024. The trend view covers all years. Profiles and capacity use a separate fixed simulation and do not describe the annual series.

The bundled GeoJSON uses Keiyo-Marakwet and Tharaka as aliases for Elgeyo Marakwet and Tharaka Nithi. Boundary provenance and redistribution terms need independent confirmation before reuse. Geometry is drawn locally in an equirectangular overview. Rounding coordinates for display is unsuitable for measurement.

Run `python -m pip install -r requirements.txt`, `python -m unittest`, then `python -m streamlit run app.py`. The test checks 60 selections against the boundary file, national totals and PDF generation.
