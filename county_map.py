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

COLOURS = ["#d7ecf8","#99d8ed","#44aed3","#187da9","#12466f"]

def render(shapes, values, focus):
    if set(shapes) != set(values.index) or len(shapes) != 47:
        raise ValueError("County mismatch")
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="400" height="408" viewBox="0 0 350 410" role="img" aria-label="County estimates in percent">']
    for name in sorted(shapes,key=lambda n:n==focus):
        colour = COLOURS[min(4,int(values[name]//20))]
        edge, width = ("#ff9e46",3) if name==focus else ("#5c87a3",.7)
        svg.append(f'<path fill-rule="evenodd" stroke="{edge}" stroke-width="{width}" fill="{colour}" d="{shapes[name]}"><title>{escape(name)} {values[name]:.1f}%</title></path>')
    return ''.join(svg)+'</svg>'
