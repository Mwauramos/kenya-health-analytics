"""Draw a geographic overview entirely from the local WGS84 boundary file."""
from html import escape

def paths(geo):
    features={}
    for item in geo['features']:
        shape=item['geometry']
        polygons=shape['coordinates'] if shape['type']=='MultiPolygon' else [shape['coordinates']]
        parts=[]
        for polygon in polygons:
            for ring in polygon:
                points=[]
                for lon,lat,*_ in ring:
                    # Equirectangular projection centred near the equator.
                    point=f'{(lon-33.5)*40:.1f},{(5.7-lat)*40:.1f}'
                    if not points or points[-1]!=point:
                        points.append(point)
                if len(points)>2:
                    parts.append('M'+' '.join(points)+'Z')
        features[item['properties']['COUNTY']]=''.join(parts)
    return features

def map_html(shapes,rows):
    if set(shapes)!=set(rows.boundary) or len(rows)!=47:
        raise ValueError("County boundaries did not match")
    colours=['#d3f0eb','#8ad4cc','#3aa9a3','#157675','#09454f']
    low,high=rows.cases.min(),rows.cases.max()
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="390" height="440" viewBox="0 0 390 440" style="display:block;width:100%;max-height:390px;margin:auto" role="img" aria-label="Simulated county cases. Exact values follow in the table.">']
    for r in rows.itertuples():
        level=min(4,int(5*(r.cases-low)/max(high-low,1)))
        svg.append(f'<path fill-rule="evenodd" stroke="#416566" stroke-width=".5" fill="{colours[level]}" d="{shapes[r.boundary]}"><title>{escape(r.county)} · {r.cases:,}</title></path>')
    svg.append('</svg>')
    key=''.join(f'<span style="display:inline-block;background:{c};width:26px;height:12px"></span>' for c in colours)
    return ''.join(svg)+f'<div style="text-align:center">{low:,} &nbsp; {key} &nbsp; {high:,} cases</div>'
