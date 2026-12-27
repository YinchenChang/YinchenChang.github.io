"""Software AI and physical AI maps for the public site, built from the AI supply-chain project's maps.

Sources (a local clone of YinchenChang/company-models):
  software_ai/map/dist/data.json    AI 軟體地圖
  physical_ai/map/dist/data.json    實體 AI 地圖
The compute map (markets/invest_map) stays with tools/build_coverage.py; run that first, then this.

Writes:
  _data/map_software.json, _data/map_physical.json   map layers for the map page (public, sanitized)
  software/<slug>/index.html, physical/<slug>/index.html   company pages (Chinese profile)
  models/software/<folder>.html, models/physical/<folder>.html   mirrored model pages (non-Taiwan only); the
      published 個股閱讀頁 when there is one (build_coverage.reading_pages), else the model HTML

Taiwan rule (Andy 2026-10-31, applied to all three maps on 2026-12-11):
  Taiwan-listed stocks show no target price and nothing that reveals it: no upside (upside x price gives the
  target), no pessimistic case, no rating (SHOW_TW_RATING in build_coverage.py), no model page, and no profile
  line that quotes a valuation. Other markets are published as the maps show them.
  Taiwan is decided from every field the source has (currency, the map's own tw flag, the market column);
  any one of them is enough. A market value this script does not know stops the build instead of guessing.
  Companies whose main map is the compute map (跨圖) link to that map's company page and take nothing from here.
A guard checks every output before anything is written; one hit stops the build.

Run:  python3 tools/build_coverage.py /path/to/company-models
      python3 tools/build_maps.py /path/to/company-models
"""
import argparse, html, json, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_coverage as bc  # noqa: E402  (shared Taiwan filters and page helpers)

SITE = bc.SITE
KNOWN_MARKETS = ("台", "美", "日", "陸", "港", "韓", "歐", "未上市", "印", "加", "澳",
                 "SpaceX 旗下")  # Anysphere (US, San Francisco), acquired by SpaceX 2026-08; not Taiwan
# keys a Taiwan item may carry in the public map data; everything else is dropped before the guard
TW_ITEM_KEYS = {"tk", "name", "tw", "url", "new"}
VAL_KEYS = {"rating", "price", "target", "upside", "bear", "model_url"}

SOFT_LAYER_EN = {"S1": "Data and infrastructure software", "S2": "Enterprise applications", "S3": "Services",
                 "S4": "Internet platforms", "S5": "AI-native applications"}
SOFT_LAYER_Q = {"S1": ("資料、資安與開發工具：AI 讓用量變大還是變小？", "Data, security and developer tools: does AI grow usage or shrink it?"),
                "S2": ("記錄系統與席位：代理會取代席位，還是成為新的計價單位？", "Systems of record and seats: do agents replace seats or become the new unit of pricing?"),
                "S3": ("按人天計價的服務被 AI 通縮多少？", "How much does AI deflate services priced by the hour?"),
                "S4": ("廣告、電商、遊戲與內容：AI 增量大於分流嗎？", "Ads, commerce, games and content: does AI add more than it diverts?"),
                "S5": ("原生應用的毛利撐得住嗎？", "Can AI-native apps hold their margins?")}
SOFT_SUB_EN = {"DATA": "Data platforms, databases and observability", "SEC": "Security", "DEV": "Developer tools and DevOps",
               "CRM": "Front office: CRM, service and marketing automation", "ERP": "ERP, finance and supply chain (systems of record)",
               "HCM": "HR, payroll and recruiting", "WFL": "Workflow, ITSM and process automation (incl. RPA)",
               "PRD": "Design, documents and collaboration", "VRT": "Vertical software and professional information",
               "ITS": "IT services, consulting and outsourcing", "BPO": "Business process outsourcing and contact centers",
               "ADS": "Digital advertising: search, social and ad tech", "AGY": "Ad agencies and marketing services",
               "ECM": "E-commerce, travel and local services", "GAM": "Games", "CNT": "Content, streaming and IP",
               "AIN": "AI-native applications and agents"}
PHYS_GROUP_EN = {"1": ("Robotaxi", "When does cost per mile drop below fares and car ownership? Who keeps the mileage revenue?"),
                 "2": ("Smart cars (four-wheeled robots)", "Autonomy penetration x intelligent content per car"),
                 "3": ("Industrial robots (incl. cobots)", "Can AI move robots from fixed stations to flexible lines?"),
                 "4": ("Humanoid robots", "When do BOM, price and payback cross the threshold?"),
                 "5": ("Warehouse and logistics automation", "Cost per order line and payback"),
                 "6A": ("Transmission and actuation", "Units per robot, price curves, capacity bottlenecks"),
                 "6B": ("Sensing", "Vision only or multi-sensor? Content per robot and per car"),
                 "6C": ("End effectors", "Can dexterity, life and cost pass together?"),
                 "6D": ("Compute, batteries and harnesses", "Who takes the content shared with electric vehicles?")}
PHYS_SEG_EN = {"RT": "Robotaxi operators", "ADAS": "ADAS and autonomy systems (Tier 1 and chip platforms)",
               "HUM": "Humanoid robot makers", "IND": "Industrial robot makers (incl. cobots)",
               "WH": "Warehouse and logistics automation", "EVC": "Smart-car makers (autonomy drives the valuation)",
               "PNE": "Pneumatics and grippers", "FAS": "Industrial sensing and machine vision",
               "BYW": "By-wire chassis (steering and braking)", "RED": "Precision reducers (harmonic, RV, planetary)",
               "SCR": "Planetary roller screws and linear motion", "MOT": "Motors, drives and encoders",
               "ACT": "Actuator modules (Tier 1)", "HAND": "Dexterous hands", "VIS": "Vision sensing (CIS, lenses, depth cameras)",
               "LDR": "LiDAR", "FRC": "Force, torque and tactile sensing", "CMP": "Compute chips",
               "BAT": "Batteries", "HAR": "Harnesses, connectors and structural parts", "ODM": "Contract assembly"}


def market_is_tw(mkt, tk):
    m = (mkt or "").strip()
    if not m.startswith(KNOWN_MARKETS):
        sys.exit(f"STOP — unknown market {mkt!r} for {tk}; add it to KNOWN_MARKETS after checking whether it is Taiwan")
    return "台" in m


def base_tk(tk):
    return str(tk).split("-")[0]


def compute_index():
    """tk -> compute-map company page (already sanitized by build_coverage.py)."""
    cov = json.loads((SITE / "_data/coverage.json").read_text(encoding="utf-8"))
    out = {}
    for r in cov["items"]:
        url = f'/stocks/{r["slug"]}/' if r["has_profile"] else r.get("model_url")
        out[str(r["tk"])] = {"url": url, "tw": r["tw"]}
    return out


def page(kind, r, prof, back_zh):
    """One company page; same layout as the compute map's /stocks/ pages."""
    tw = r["tw"]
    pm = prof["meta"]
    head = bc.front(f'{r["name"]}（{r["tk"]}）', f'/{kind}/{r["slug"]}/', "zh", "/map/")
    out = [head, bc.CSS]
    if r.get("new"):
        out.append(f'<p class="cov-note">更新 {r["new"]} <span data-new="{r["new"]}"></span></p>')
    one = prof.get("oneliner") or ""
    out.append(f'<p>{bc.hover(bc.sanitize_tw(one) if tw else bc.sanitize_tw_peers(one))}</p>')
    facts = [("上市", pm.get("listing")), ("總部", pm.get("hq")), ("地圖", back_zh), ("次產業", r.get("seg")),
             ("模型版本", f'{r["model_ver"]}（{r["model_date"]}）' if r.get("model_ver") else None)]
    out.append("<p>" + "<br>".join(f"<b>{k}</b>：{bc.hover(v)}" for k, v in facts if v) + "</p>")
    if not tw and (r.get("rating") or r.get("target") is not None):
        out.append('<div class="kpi">' + "".join(
            f"<div><span>{k}</span><b>{v}</b></div>" for k, v in [
                ("評等", r.get("rating") or "—"), ("現價", bc.fmt_px(r.get("price"), r["ccy"])),
                ("目標價", bc.fmt_px(r.get("target"), r["ccy"])), ("上檔空間", bc.fmt_pct(r.get("upside")))]) + "</div>")
    if not tw and r.get("model_url"):
        out.append(f'<p><a href="{{{{ \'{r["model_url"]}\' | relative_url }}}}">開啟完整個股模型</a></p>')
    if tw:
        out.append('<p class="cov-note">台股只列公司資料。</p>')
    for sec, frag in prof["sections"].items():
        if sec == "來源":
            continue
        frag = bc.sanitize_tw(frag) if tw else bc.sanitize_tw_peers(frag)
        if not bc.strip_tags(frag).strip():
            continue
        out.append(f"<h2>{html.escape(sec)}</h2>\n{bc.hover(frag)}")
    out.append(f'<p class="cov-note">資料日 {pm.get("asof", "")}。數字出處：滑鼠停在虛線底數字或 ⓘ 上即顯示。'
               f'研究整理，非投資建議。<a href="{{{{ \'/zh/map/\' | relative_url }}}}">回 AI 投資地圖</a></p>')
    return "\n".join(out) + "\n"


def item(r, link):
    it = {"tk": r["tk"], "name": r["short"] or r["name"], "tw": r["tw"], "url": link, "new": r.get("new")}
    return it


# ---------------- software ----------------

def software(cm, comp, out, mirrors, rows):
    d = json.loads((cm / "software_ai/map/dist/data.json").read_text(encoding="utf-8"))
    models, profiles = d["models"], d["profiles"]
    pos = {p["tk"]: p for p in d["position"]}
    layers = []
    for L in d["layers"]:
        q = SOFT_LAYER_Q.get(L["code"], ("", ""))
        segs = []
        for sc in L["subs"]:
            sub = next(s for s in d["subs"] if s["code"] == sc)
            items = []
            for c in sorted(sub["companies"], key=lambda c: -(c.get("score") or 0)):
                p = pos[c["tk"]]
                m = models.get(p["tk"]) or {}
                tw = market_is_tw(p["market"], p["tk"]) or m.get("ccy") == "TWD"
                r = {"tk": p["tk"], "slug": bc.slug(p["tk"]), "name": p["name"], "short": p.get("short"), "tw": tw,
                     "seg": sub["name"], "ccy": m.get("ccy")}
                link = None
                if "跨圖" in (p.get("map_owner") or "") and base_tk(p["tk"]) in comp:
                    link = comp[base_tk(p["tk"])]["url"]
                    r["tw"] = r["tw"] or comp[base_tk(p["tk"])]["tw"]
                elif m:
                    r.update(model_ver=m.get("version"), model_date=m.get("date"), new=m.get("date"))
                    if not tw:
                        val = lambda k: (m.get(k) or {}).get("value")
                        r.update(rating=m.get("tier"), price=val("price"), target=val("tp"), upside=val("upside"))
                        src = cm / "software_ai" / m["folder"] / "dist" / m["xlsx"].replace(".xlsx", ".html")
                        src = bc.reading_pages(cm).get(m["folder"]) or (src if src.exists() else None)
                        if src:
                            mirrors[f'software/{m["folder"]}.html'] = src
                            r["model_url"] = f'/models/software/{m["folder"]}.html'
                    if p["tk"] in profiles:
                        out[f'software/{r["slug"]}/index.html'] = page("software", r, profiles[p["tk"]], "AI 軟體地圖")
                        link = f'/software/{r["slug"]}/'
                    else:
                        link = r.get("model_url")
                rows.append(r)
                items.append(item(r, link))
            segs.append({"zh": sub["name"], "en": SOFT_SUB_EN.get(sc, sub["name"]), "q": sub.get("question"), "items": items})
        layers.append({"zh": {"n": L["title"], "q": q[0]}, "en": {"n": SOFT_LAYER_EN.get(L["code"], L["title"]), "q": q[1]},
                       "segs": segs})
    meta = d["meta"]
    return {"version": meta.get("version"), "built": meta.get("built"), "prices": meta.get("price_dates"),
            "n": len(d["position"]), "n_model": len(models), "layers": layers}


# ---------------- physical ----------------

def physical(cm, comp, out, mirrors, rows):
    d = json.loads((cm / "physical_ai/map/dist/data.json").read_text(encoding="utf-8"))
    val, models, profiles = d["valuation"], d["models"], d["profiles"]
    segname = {s["code"]: s["name"] for s in d["segments"]}
    layers = []
    for g in d["groups"]:
        segs = []
        for sc in g["subs"]:
            items = []
            for p in sorted((x for x in d["positions"] if x["seg"] == sc), key=lambda x: -(x.get("score") or 0)):
                v = val.get(p.get("val_key")) or {}
                m = models.get(p.get("val_key")) or {}
                tw = market_is_tw(p["mkt"], p["tk"]) or bool(v.get("tw")) or v.get("ccy") == "TWD"
                r = {"tk": p["tk"], "slug": bc.slug(p["tk"]), "name": p["name"], "short": None, "tw": tw,
                     "seg": segname.get(sc), "ccy": v.get("ccy")}
                link = None
                cross = p.get("cross") and "AI 算力地圖" in (v.get("map") or p.get("mapnote") or "")
                if cross and base_tk(p["tk"]) in comp:
                    link = comp[base_tk(p["tk"])]["url"]
                    r["tw"] = r["tw"] or comp[base_tk(p["tk"])]["tw"]
                else:
                    if m:
                        r.update(model_ver=m.get("ver"), model_date=m.get("date"), new=m.get("date"))
                    if v and not tw:
                        r.update(rating=v.get("tier"), price=v.get("close"), target=v.get("tp"), upside=v.get("up"))
                        src = cm / "physical_ai" / m["folder"] / "dist" / m["file"] if m else None
                        src = (bc.reading_pages(cm).get(m["folder"]) if m else None) or (src if src and src.exists() else None)
                        if src:
                            mirrors[f'physical/{m["folder"]}.html'] = src
                            r["model_url"] = f'/models/physical/{m["folder"]}.html'
                    if p["tk"] in profiles:
                        out[f'physical/{r["slug"]}/index.html'] = page("physical", r, profiles[p["tk"]], "實體 AI 地圖")
                        link = f'/physical/{r["slug"]}/'
                    else:
                        link = r.get("model_url")
                rows.append(r)
                items.append(item(r, link))
            segs.append({"zh": segname.get(sc, sc), "en": PHYS_SEG_EN.get(sc, segname.get(sc, sc)), "items": items})
        en = PHYS_GROUP_EN.get(g["code"], (g["name"], g["q"]))
        layers.append({"zh": {"n": g["name"], "q": g["q"]}, "en": {"n": en[0], "q": en[1]}, "segs": segs})
    meta = d["meta"]
    return {"version": meta.get("version"), "built": meta.get("built"), "prices": meta.get("close_date"),
            "n": meta.get("n_pos"), "n_model": len(val), "layers": layers}


def build(cm: Path):
    comp = compute_index()
    # Taiwan names across all three maps, so overseas pages also drop rows quoting a Taiwan peer's valuation
    bc.TW_NAMES.clear()
    a = json.loads((cm / "markets/invest_map/dist/data.json").read_text(encoding="utf-8"))
    bc.TW_NAMES.update(n for v in a["valuation"] if bc.is_tw(v) for n in (v.get("name"), v.get("tk")) if n)
    p = json.loads((cm / "physical_ai/map/dist/data.json").read_text(encoding="utf-8"))
    s = json.loads((cm / "software_ai/map/dist/data.json").read_text(encoding="utf-8"))
    for x in p["positions"]:
        if market_is_tw(x["mkt"], x["tk"]):
            nm = re.split(r"[（(]", x["name"])[0].strip()
            bc.TW_NAMES.update({nm, nm.split()[0], base_tk(x["tk"])})
    for x in s["position"]:
        if market_is_tw(x["market"], x["tk"]):
            bc.TW_NAMES.update({x["short"] or x["name"], base_tk(x["tk"])})

    out, mirrors, rows = {}, {}, []
    maps = {"software": software(cm, comp, out, mirrors, rows), "physical": physical(cm, comp, out, mirrors, rows)}
    for k, mp in maps.items():
        for L in mp["layers"]:
            for sg in L["segs"]:
                for it in sg["items"]:
                    if it["tw"]:
                        for key in list(it):
                            if key not in TW_ITEM_KEYS:
                                del it[key]
        out[f"_data/map_{k}.json"] = json.dumps(mp, ensure_ascii=False, indent=1)

    # ---- guard: no Taiwan valuation anywhere ----
    problems = []
    for r in rows:
        if not r["tw"]:
            continue
        for k in VAL_KEYS:
            if r.get(k) is not None:
                problems.append(f"{r['tk']}: field {k} set")
    for rel, body in out.items():
        if rel.startswith("_data/"):
            for L in json.loads(body)["layers"]:
                for sg in L["segs"]:
                    for it in sg["items"]:
                        if it["tw"] and set(it) - TW_ITEM_KEYS:
                            problems.append(f"{rel} {it['tk']}: keys {set(it) - TW_ITEM_KEYS}")
                        if it["tw"] and it["url"] and it["url"].startswith("/models/"):
                            problems.append(f"{rel} {it['tk']}: links a model page")
    tw_pages = {f'{kind}/{r["slug"]}/index.html' for r in rows if r["tw"] for kind in ("software", "physical")}
    for rel in tw_pages & set(out):
        if bc.hits(out[rel]):
            problems.append(f"{rel}: {bc.hits(out[rel])}")
        if "/models/" in out[rel]:
            problems.append(f"{rel}: links a model page")
    for r in rows:
        if r["tw"] and r.get("model_url"):
            problems.append(f"{r['tk']}: model mirror")
    if problems:
        sys.exit("STOP — Taiwan valuation guard failed:\n  " + "\n  ".join(problems))

    # ---- write ----
    for kind in ("software", "physical"):
        shutil.rmtree(SITE / kind, ignore_errors=True)
        shutil.rmtree(SITE / "models" / kind, ignore_errors=True)
    for rel, body in out.items():
        f = SITE / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(body, encoding="utf-8")
    for rel, src in mirrors.items():
        f = SITE / "models" / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(bc.mirror_body(src), encoding="utf-8")
    n_tw = sum(r["tw"] for r in rows)
    print(f"software {maps['software']['version']}, physical {maps['physical']['version']}: {len(rows)} map rows "
          f"(Taiwan {n_tw}), pages {sum(1 for k in out if not k.startswith('_data'))}, models mirrored {len(mirrors)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("company_models", type=Path)
    build(ap.parse_args().company_models)
