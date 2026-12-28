import json
from county_map import paths, map_html
from pathlib import Path
import plotly.express as px
import streamlit as st
from data import COUNTY_DF, TS_DF, NAT_DF, COUNTIES, DISEASES, YEARS, selected_counts
from report import generate_report

st.set_page_config(page_title="County analytics lab",layout="wide")
st.caption("KENYA   /   ANALYTICS LAB")
st.title("County health explorer")
st.info("Synthetic data • All numbers are simulated. County names and boundaries provide geographic context only.")
with st.sidebar:
    st.subheader("Explore the simulation")
    disease=st.selectbox("Disease",DISEASES)
    year=st.selectbox("Year for map and report",YEARS[::-1])
    counties=st.multiselect("Compare up to six counties",sorted(COUNTIES),default=COUNTIES[:4],max_selections=6)
    st.caption("The map includes all counties. Trends span 2015–2024. Capacity indicators are a separate simulation without a time dimension.")
    st.markdown("[Source code](https://github.com/Mwauramos/kenya-health-analytics)")
rows=selected_counts(disease,year)
st.subheader(f"{disease} · {year}")
total=int(rows.cases.sum())
previous=int(selected_counts(disease,year-1).cases.sum()) if year>min(YEARS) else None
a,b,c=st.columns(3)
a.metric("Simulated cases",f"{total:,}",border=True)
b.metric("Change from prior year",f"{total-previous:+,}" if previous is not None else "N/A",border=True)
c.metric("Counties represented",len(rows),border=True)
area,trend,comparison,capacity,export=st.tabs(["Map & ranking","Trends","Compare","Capacity","Export"])

@st.cache_data
def boundaries():
    return paths(json.loads(Path(__file__).with_name('kenya-counties.geojson').read_text(encoding='utf8')))

with area:
    left,right=st.columns([3,2])
    with left:
        try:
            drawing,key=map_html(boundaries(),rows).split("</svg>")
            st.image(drawing+"</svg>",width=390)
            st.html(key)
        except (ValueError,KeyError,OSError):
            st.warning("Map unavailable. Use the county table below.")
    with right:
        st.write("**Highest simulated counts**")
        st.bar_chart(rows.head(10).set_index("county").cases,horizontal=True,sort="-cases",height=385)
    st.caption("Counts are sensitive to population size. They do not measure individual risk.")
    st.dataframe(rows[['county','cases']],hide_index=True,width="stretch")
with trend:
    st.subheader("All counties combined")
    st.line_chart(NAT_DF.query("disease == @disease"),x="year",y="cases",x_label="Year")
    if counties:
        st.subheader("Selected counties")
        st.line_chart(TS_DF.query("disease == @disease and county in @counties"),x="year",y="cases",color="county")
    else:
        st.info("Choose comparison counties in the sidebar.")
with comparison:
    st.subheader("County profiles")
    st.caption("These independent synthetic profiles are fixed across years. Rates and time-series counts come from separate simulations.")
    if counties:
        profiles=COUNTY_DF.set_index('county')
        st.dataframe(profiles.loc[counties].T,width="stretch")
        features=["malaria_incidence","tb_incidence","hiv_prevalence","cholera_incidence","under5_mortality"]
        relative=profiles[features]/profiles[features].max()
        long=relative.loc[counties].reset_index().melt('county')
        st.plotly_chart(px.line_polar(long,r='value',theta='variable',color='county',line_close=True,title="Share of each simulated maximum"),width="stretch")
    else:
        st.info("Choose comparison counties in the sidebar.")
with capacity:
    st.subheader("Simulated capacity across 47 counties")
    fields=['beds_per_1000','doctors_per_1000','nurses_per_1000','health_facilities']
    field=st.selectbox("Capacity measure",fields,format_func=lambda v:v.replace('_',' ').title())
    ordered=COUNTY_DF.sort_values(field,ascending=False)
    st.bar_chart(ordered.head(10),x='county',y=field,sort='-'+field)
    st.dataframe(ordered[['county',*fields]],hide_index=True,width="stretch")
with export:
    st.write(f"Download all 47 simulated county counts for {disease} in {year}.")
    prefix=f"simulated_{disease}_{year}"
    st.download_button("Download PDF",generate_report(rows,disease,year),prefix+".pdf","application/pdf")
    st.download_button("Download CSV",rows[['county','cases']].assign(year=year,disease=disease,source='synthetic').to_csv(index=False),prefix+".csv","text/csv")
