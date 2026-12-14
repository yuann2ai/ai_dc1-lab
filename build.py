import json, math, sys, os
here = os.path.dirname(os.path.abspath(__file__))
fac = json.load(open(os.path.join(here, 'data', 'fac.json'), encoding='utf-8'))['data']
geo = json.load(open(os.path.join(here, 'data', 'skorea_provinces_geo_simple.json'), encoding='utf-8'))
C = math.cos(math.radians(36.5))
def P(lon, lat): return ((lon - 124) * C * 100, (39 - lat) * 100)

paths = []
for f in geo['features']:
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    d = []
    for poly in polys:
        ring = poly[0]
        pts = [P(*p) for p in ring]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if (max(xs) - min(xs)) * (max(ys) - min(ys)) < 0.6: continue
        out = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 0.25: out.append(p)
        if len(out) < 4: continue
        d.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in out) + 'Z')
    paths.append({'n': f['properties']['name'], 'd': ''.join(d)})

CITY = {'Seoul': (37.5665, 126.978), 'Seongnam': (37.42, 127.127), 'Anyang-si': (37.394, 126.957),
        'Busan': (35.18, 129.075), 'Geumcheon-gu': (37.457, 126.895), 'Yongin-si': (37.241, 127.178),
        'Hanam-si': (37.539, 127.214), 'Gwacheon-si': (37.429, 126.988)}
rows = []
for f in fac:
    lat, lon, approx = f['latitude'], f['longitude'], False
    if lat is None:
        lat, lon = CITY[f['city']]; approx = True
    x, y = P(lon, lat)
    rows.append({k: f[k] for k in ['id', 'name', 'org_name', 'city', 'state', 'address1', 'address2', 'zipcode',
                                   'net_count', 'ix_count', 'carrier_count', 'available_voltage_services',
                                   'diverse_serving_substations', 'property', 'website', 'notes', 'aka', 'clli', 'updated', 'sales_email', 'sales_phone']}
                | {'x': round(x, 2), 'y': round(y, 2), 'approx': approx})

tpl = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
html = tpl.replace('__GEO__', json.dumps(paths, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')) \
          .replace('__DATA__', json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(html)
print(len(html), len(paths), len(rows))
