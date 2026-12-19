#!/usr/bin/env python3
"""Build the lookup data for every occupation from the OFLC wage files.

Input: the OFLC wage data zip (ALC_Export, Geography and the occupation
title table), from https://flag.dol.gov/wage-data/wage-data-downloads.

Output, in data/:
  occupations.json  [[soc, title], ...]
  areas.json        {"a": [[area_code, area_name], ...],
                     "s": {state_abbr: state_name},
                     "c": {state_abbr: [[county_name, area_index], ...]}}
  wages/<soc>.json  {"w": [[L1, L2, L3, L4, mean] or 0, ...]}  hourly dollars,
                    one entry per area in areas.json order
  build-log.txt     what was read, for checking a run
"""
import csv, io, json, os, re, sys, zipfile

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "data"
log = []


def say(*a):
    msg = " ".join(str(x) for x in a)
    log.append(msg)
    print(msg)


def rows(z, name):
    raw = z.read(name)
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    r = csv.DictReader(io.StringIO(text))
    return r.fieldnames, list(r)


def col(fields, *pats):
    for p in pats:
        for f in fields:
            if re.fullmatch(p, f.strip(), re.I):
                return f
    for p in pats:
        for f in fields:
            if re.search(p, f.strip(), re.I):
                return f
    raise SystemExit(f"no column like {pats} in {fields}")


z = zipfile.ZipFile(src)
names = z.namelist()
say("zip files:", names)


def find(pat):
    for n in names:
        if re.search(pat, os.path.basename(n), re.I) and n.lower().endswith(".csv"):
            return n
    raise SystemExit(f"no file like {pat}")


alc_n, geo_n = find(r"^ALC_Export"), find(r"^Geography")
try:
    occ_n = find(r"soc.*occ|occ.*soc")
except SystemExit:
    occ_n = None

gf, geo = rows(z, geo_n)
say("Geography columns:", gf, "rows:", len(geo))
g_area = col(gf, r"area", r"area.?code")
g_name = col(gf, r"area.?name")
g_st = col(gf, r"state.?ab", r"stateab")
g_stn = col(gf, r"state")
g_cty = col(gf, r"county.?town.?name", r"county")

af, alc = rows(z, alc_n)
say("ALC_Export columns:", af, "rows:", len(alc))
a_area = col(af, r"area")
a_soc = col(af, r"soc.?code", r"soc")
a_l = [col(af, rf"level.?{i}") for i in (1, 2, 3, 4)]
a_avg = col(af, r"average", r"mean")

titles = {}
if occ_n:
    of, occ = rows(z, occ_n)
    say("Occupation columns:", of, "rows:", len(occ))
    o_soc = col(of, r"soc.?code", r"soc")
    o_t = col(of, r"title")
    for r in occ:
        s = r[o_soc].strip()[:7]
        if s and r[o_t].strip():
            titles.setdefault(s, r[o_t].strip())

def clean(v):
    # the OFLC file carries a stray control byte in "Mayaguez"
    return v.strip().replace("\x81u", "\u00fc").replace("\x81", "")


# areas
area_name, states, counties = {}, {}, {}
for r in geo:
    code = r[g_area].strip()
    if not code:
        continue
    area_name.setdefault(code, clean(r[g_name]))
    st = r[g_st].strip()
    stn = clean(r[g_stn])
    states.setdefault(st, stn.title() if stn.isupper() else stn)
    cty = clean(r[g_cty])
    counties.setdefault(st, {})[cty.title() if cty.isupper() else cty] = code
codes = sorted(area_name, key=lambda c: area_name[c])
idx = {c: i for i, c in enumerate(codes)}


def num(v):
    try:
        f = float(str(v).replace(",", "").replace("$", ""))
        return round(f, 2) if f > 0 else 0
    except ValueError:
        return 0


wages = {}
skipped = 0
for r in alc:
    soc = r[a_soc].strip()[:7]
    code = r[a_area].strip()
    if code not in idx or not re.fullmatch(r"\d\d-\d{4}", soc):
        skipped += 1
        continue
    v = [num(r[c]) for c in a_l] + [num(r[a_avg])]
    if not any(v[:4]):
        continue
    wages.setdefault(soc, [0] * len(codes))[idx[code]] = v
say("areas:", len(codes), "states:", len(states), "occupations with wages:", len(wages), "skipped rows:", skipped)

os.makedirs(os.path.join(out, "wages"), exist_ok=True)
occ_list = sorted([s, titles.get(s, "")] for s in wages)
missing = [s for s, t in occ_list if not t]
say("occupations without a title:", len(missing), missing[:20])
dump = lambda o: json.dumps(o, separators=(",", ":"), ensure_ascii=False)
with open(os.path.join(out, "occupations.json"), "w", encoding="utf-8") as f:
    f.write(dump(occ_list))
with open(os.path.join(out, "areas.json"), "w", encoding="utf-8") as f:
    f.write(dump({
        "a": [[c, area_name[c]] for c in codes],
        "s": states,
        "c": {st: sorted([n, idx[c]] for n, c in cs.items()) for st, cs in counties.items()},
    }))
for soc, w in wages.items():
    with open(os.path.join(out, "wages", soc + ".json"), "w", encoding="utf-8") as f:
        f.write(dump({"w": w}))
sample = wages.get("15-1252")
if sample:
    for c in codes:
        if "Seattle" in area_name[c]:
            say("check 15-1252", area_name[c], sample[idx[c]])
with open(os.path.join(out, "build-log.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")
