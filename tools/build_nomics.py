"""Mirror the five -nomics pages onto the public site under /nomics/.

Source: the published pages on company-models' gh-pages branch (export it first):
  git -C <company-models> fetch --depth 1 origin gh-pages
  mkdir /tmp/ghp && git -C <company-models> archive FETCH_HEAD tokenomics wattonomics siliconomics \
      software_ai/adoptonomics physical_ai/robonomics | tar -x -C /tmp/ghp
  python3 tools/build_nomics.py /tmp/ghp --cm <company-models>
  python3 tools/check_tw.py <company-models>        # covers nomics/ too; must pass before publishing

What it does to each page:
  * Taiwan rule (Andy 2026-10-31): drops every table row, list item or paragraph that names a Taiwan company
    and also carries a valuation word (same filter as the company pages, build_coverage.sanitize_tw_peers).
  * Links that leave the page's own folder (back to the company-models map, xlsx downloads) are removed or
    pointed at this site's map, so readers stay on pages that passed the Taiwan check.
  * Stops if a page names an employer (public-site rule: no employer names).
Pages carry no front matter, so Jekyll copies them unchanged.
"""
import argparse, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_coverage as bc  # noqa: E402
import build_maps as bm  # noqa: E402

SITE = bc.SITE
# source folder on gh-pages -> folder on this site, and where its "back" link should go
NOMICS = {"tokenomics": ("tokenomics", "/zh/map/#compute"),
          "wattonomics": ("wattonomics", "/zh/map/#compute"),
          "siliconomics": ("siliconomics", "/zh/map/#compute"),
          "software_ai/adoptonomics": ("adoptonomics", "/zh/map/#software"),
          "physical_ai/robonomics": ("robonomics", "/zh/map/#physical")}
EMPLOYER = ["玉山投信", "第一金投信", "E.SUN Investment", "First Securities Investment Trust"]


def fix_links(text, back):
    text = re.sub(r'href=(["\'])\.\./\1', f'href="{back}"', text)                    # back to the map
    text = re.sub(r'<a\b[^>]*href=(["\'])[^"\']*\.xlsx\1[^>]*>(.*?)</a>', r"\2", text, flags=re.S)  # downloads
    return text


def build(ghp: Path, cm: Path):
    # Taiwan names from all three maps, for the row filter
    bc.TW_NAMES.clear()
    import json
    a = json.loads((cm / "markets/invest_map/dist/data.json").read_text(encoding="utf-8"))
    bc.TW_NAMES.update(n for v in a["valuation"] if bc.is_tw(v) for n in (v.get("name"), v.get("tk")) if n)
    p = json.loads((cm / "physical_ai/map/dist/data.json").read_text(encoding="utf-8"))
    for x in p["positions"]:
        if bm.market_is_tw(x["mkt"], x["tk"]):
            nm = re.split(r"[（(]", x["name"])[0].strip()
            bc.TW_NAMES.update({nm, nm.split()[0]})
    s = json.loads((cm / "software_ai/map/dist/data.json").read_text(encoding="utf-8"))
    for x in s["position"]:
        if bm.market_is_tw(x["market"], x["tk"]):
            bc.TW_NAMES.add(x["short"] or x["name"])
    # numeric tickers alone are too short to judge a row by; the names carry the filter
    bc.TW_NAMES.difference_update({n for n in list(bc.TW_NAMES) if re.fullmatch(r"\d+", str(n))})

    out, problems, dropped = {}, [], 0
    for src, (dst, back) in NOMICS.items():
        for f in sorted((ghp / src).glob("*.html")):
            t = f.read_text(encoding="utf-8")
            n0 = len(re.findall(r"</(?:tr|li|p)>", t))
            t = bc.sanitize_tw_peers(fix_links(t, back))
            dropped += n0 - len(re.findall(r"</(?:tr|li|p)>", t))
            hit = [w for w in EMPLOYER if w in t]
            if hit:
                problems.append(f"{src}/{f.name}: employer name {hit}")
            out[f"nomics/{dst}/{f.name}"] = t
        if not any(k.startswith(f"nomics/{dst}/") for k in out):
            problems.append(f"{src}: no page found")
    if problems:
        sys.exit("STOP — nomics check failed:\n  " + "\n  ".join(problems))
    shutil.rmtree(SITE / "nomics", ignore_errors=True)
    for rel, body in out.items():
        f = SITE / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(body, encoding="utf-8")
    print(f"nomics: {len(out)} pages, rows dropped by the Taiwan filter {dropped}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("gh_pages_export", type=Path)
    ap.add_argument("--cm", type=Path, required=True, help="company-models clone (for the Taiwan lists)")
    a = ap.parse_args()
    build(a.gh_pages_export, a.cm)
