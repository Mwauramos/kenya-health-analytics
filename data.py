from pathlib import Path
import pandas as pd

LABELS = {
    "water_basic":"At least basic drinking water",
    "sufficient":"Sufficient drinking water",
    "sanitation_basic":"At least basic sanitation",
    "surface":"Surface water",
    "open_defecation":"Open defecation",
    "water_limited":"Limited water service",
    "water_unimproved":"Unimproved water source",
    "sanitation_limited":"Shared improved sanitation",
    "sanitation_unimproved":"Unimproved sanitation",
}
NOTES = {
    "water_basic":"An improved source on the premises or within a 30-minute round trip, including queuing.",
    "sufficient":"Enough drinking water when needed in the month before the survey. This measures quantity, independently of source type.",
    "sanitation_basic":"Use of improved sanitation facilities that are not shared with other households.",
    "surface":"Drinking water taken directly from a river, dam, lake, pond, stream, canal or irrigation channel.",
    "open_defecation":"No sanitation facility, including use of a field or bush.",
    "water_limited":"An improved water source with a round trip over 30 minutes or an unknown collection time.",
    "water_unimproved":"Water from an unprotected dug well or unprotected spring.",
    "sanitation_limited":"An improved facility shared with other households.",
    "sanitation_unimproved":"Facilities such as a pit without a slab, a hanging latrine or a bucket.",
}
SOURCES = {k:("16.4C",611) if k=="sufficient" else ("16.2C",607) if k.startswith("water") or k=="surface" else ("16.7C",615) for k in LABELS}
DATA = pd.read_csv(Path(__file__).with_name("kdhs.csv")).set_index("county",verify_integrity=True)
COUNTIES = DATA.drop("Kenya")

def ranking(key):
    out = COUNTIES[[key,"persons"]].sort_values(key,ascending=False,kind="stable").copy()
    out["gap_pp"] = (out[key]-DATA.loc["Kenya",key]).round(1)
    return out.reset_index()
