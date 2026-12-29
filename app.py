import json
from pathlib import Path
import streamlit as st
import plotly.graph_objects as go
from data import COUNTIES, DATA, LABELS, NOTES, SOURCES, ranking
from county_map import paths, render, COLOURS
from report import generate_report
from rebuild import URL

st.set_page_config(page_title="Water & sanitation | Kenya",layout="wide")

@st.cache_data
def shapes():
    return paths(json.loads(Path(__file__).with_name("kenya-counties.geojson").read_text()))

with st.sidebar:
    st.caption("KENYA  /  COUNTY HEALTH EXPLORER")
    st.header("Explore the survey")
    key = st.selectbox("Indicator",list(LABELS),format_func=LABELS.get)
    names = list(COUNTIES.index)
    focus = st.selectbox("Focus county",names,index=names.index("Mombasa"))
    table,page = SOURCES[key]
    st.divider()
    st.caption("SOURCE  /  KDHS 2022")
    st.write(NOTES[key])
    st.markdown(f"[Open table {table} ↗]({URL}#page={page})")
    st.markdown("[Code & methodology ↗](https://github.com/Mwauramos/kenya-health-analytics)")
    st.caption("Survey estimates for usual residents. The national figure comes directly from the survey.")
st.caption("KENYA     /     47 COUNTIES     /     2022 DEMOGRAPHIC AND HEALTH SURVEY")
st.title("Water & sanitation")
st.write(f"**{LABELS[key]}** · {NOTES[key]}")
v,n = DATA.loc[focus,key], DATA.loc["Kenya",key]
gap = v-n
for col,label,value in zip(st.columns(3),[focus,"Kenya","County minus Kenya"],[f"{v:.1f}%",f"{n:.1f}%",f"{gap:+.1f} pp"]):
    col.metric(label,value,border=True)
overview, compare, records = st.tabs(["Map","Compare","Exports"])
with overview:
    left,right = st.columns([1,1.15])
    with left.container(border=True):
        st.subheader("Across Kenya")
        st.caption(f"{focus} is outlined in orange. Darker blue means a higher percentage.")
        st.image(render(shapes(),COUNTIES[key],focus),width="stretch")
        st.html('<div style="display:flex;justify-content:space-between;font-size:0.8rem">'+''.join(f'<span style="width:20%;text-align:center;border-top:9px solid {colour}">{i*20}–{i*20+20}%</span>' for i,colour in enumerate(COLOURS))+'</div>')
    with right.container(border=True):
        st.subheader(f"{focus} in context")
        st.caption("Share of usual residents · five highest and five lowest estimates, plus the focus county when outside those groups.")
        rows=ranking(key)
        show=rows.loc[(rows.index<5)|(rows.index>=42)|(rows.county==focus)].iloc[::-1]
        fig=go.Figure(go.Bar(y=show.county,x=show[key],orientation="h",
            marker_color=["#EB8B35" if name==focus else "#288FB8" for name in show.county],
            text=[f"{x:.1f}%" for x in show[key]],textposition="outside",cliponaxis=False,
            hovertemplate="%{y} · %{x:.1f}%<extra></extra>"))
        fig.add_vline(x=n,line_dash="dot",line_color="#8296aa")
        fig.update_layout(height=389,margin=dict(l=0,r=15,t=8,b=0),xaxis=dict(range=[0,130],visible=False),yaxis=dict(automargin=True),bargap=.42)
        st.plotly_chart(fig,theme="streamlit",config={"displayModeBar":False})
        st.caption(f"Dotted line = Kenya ({n:.1f}%). Ties are ordered alphabetically.")
    st.caption("pp = percentage points. Differences are descriptive. Sampling uncertainty is not shown.")
with compare:
    extra=st.multiselect("Add up to four counties",[x for x in names if x!=focus],default=["Nairobi" if focus!="Nairobi" else "Mombasa"],max_selections=4,key="peers-"+focus)
    frame=DATA.loc[[focus,*extra,"Kenya"],list(LABELS)].rename(columns=LABELS).T
    st.dataframe(frame.map(lambda x:f"{x:.1f}%"),width="stretch",height=363)
    st.info("Basic drinking water describes the source and collection time. Sufficiency asks whether there was enough drinking water in the last month. They can differ even in the same county.")
with records:
    st.subheader(LABELS[key])
    st.dataframe(rows.rename(columns={"county":"County",key:"Estimate (%)","persons":"Survey base","gap_pp":"Gap (pp)"}),hide_index=True,width="stretch")
    st.caption("Survey base is the published number of persons, not the county population. The CSV includes all indicators and the national row.")
    a,b=st.columns(2)
    a.download_button("Download all estimates · CSV",DATA.to_csv().encode(),"kenya-kdhs-2022.csv","text/csv")
    b.download_button(f"Download {focus} brief · PDF",generate_report(focus,key),f"{focus}-kdhs-2022.pdf","application/pdf")
st.markdown(f"[KNBS & ICF · KDHS 2022, Table {table}]({URL}#page={page}) · [Boundaries © geoBoundaries](https://www.geoboundaries.org/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)")
