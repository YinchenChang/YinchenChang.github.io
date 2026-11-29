"""Charts for the 2026-11-29 essay: a reading of Groundbreaker's "The Teaser Period" (2026-08-20)
checked against my own models (zh and en). Writes _includes/charts/2026-11-29/<name>-<lang>.svg.
Sources:
  - Article figures (author's models, read from the essay's charts): 0.47 / 1.66 / 2.13 tn; subprime 1.30 tn;
    OpenAI and Anthropic compute ÷ planned revenue 2025-2030; OpenAI committed compute cost 2026-2030
  - My figures: OpenAI cash model v0.6.6 (compute cost 2026-2030), Wattonomics v0.3.9 (new IT GW per year
    and evidence share), as compiled on 2026-11-29
Run: python3 tools/charts_20261129.py
"""
from pathlib import Path

from charts_20261114 import (AQUA, AXIS, BLUE, GRID, INK, INK2, MUTED, ORANGE, YELLOW,
                             esc, grouped, hbars, svg, text)

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "_includes/charts/2026-11-29"
RED = "#c43b3a"
GREY = "#b9b7af"


def lifecycle(L):
    zh = L == "zh"
    W, H, l, r, t, b = 680, 250, 60, 20, 40, 60
    x = lambda yr: l + yr / 12.5 * (W - l - r)
    y = lambda v: t + (1.4 - v) / 1.4 * (H - t - b)
    o = [f'<rect x="{x(0):.1f}" y="{t}" width="{x(2.5) - x(0):.1f}" height="{H - t - b}" fill="{YELLOW}" opacity="0.18"/>',
         text((x(0) + x(2.5)) / 2, t - 8, "建設期＝優惠期（24–36 個月）" if zh else "Build = teaser (24-36 months)", 11.5, INK2, "middle", 600),
         text((x(2.5) + x(12.5)) / 2, t - 8, "計費期十年：用不用都要付" if zh else "Ten billing years: pay whether used or not", 11.5, INK2, "middle", 600)]
    for v in (0, 0.6, 1.2):
        o.append(f'<line x1="{l}" x2="{W - r}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}"/>')
        o.append(text(l - 6, y(v) + 4, f"{v:g}", 11, MUTED, "end"))
    pts = f"{x(0):.1f},{y(0):.1f} {x(2.5):.1f},{y(0):.1f} {x(2.5):.1f},{y(1.2):.1f} {x(12.5):.1f},{y(1.2):.1f}"
    o.append(f'<polyline fill="none" stroke="{ORANGE}" stroke-width="3" points="{pts}"/>')
    o.append(f'<line x1="{x(2.5):.1f}" x2="{x(2.5):.1f}" y1="{t}" y2="{H - b}" stroke="{RED}" stroke-dasharray="5 4"/>')
    o.append(text(x(2.5) + 6, y(1.2) - 8, "起租：每年 12 億美元" if zh else "Commencement: $1.2bn a year", 12, INK, "start", 600))
    o.append(text(x(0.2), y(0) - 8, "買方幾乎不付錢" if zh else "Buyer pays almost nothing", 12, INK, "start", 600))
    for yr, lab in [(0, "簽約" if zh else "Sign"), (2.5, "起租" if zh else "Start"), (7.5, "第 7.5 年" if zh else "Year 7.5"), (12.5, "期滿" if zh else "End")]:
        o.append(text(x(yr), H - b + 16, lab, 11.5, INK2, "middle"))
    o.append(text(l, H - 10, "買方每年付款（十億美元）；原文的示意合約：120 億美元、十年期" if zh else "Buyer's annual payment ($bn); the essay's illustrative $12bn, ten-year contract", 11.5, MUTED))
    return svg(W, H, "".join(o), "contract lifecycle")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    yrs = ["2025", "2026", "2027", "2028", "2029", "2030"]
    for L in ("zh", "en"):
        zh = L == "zh"
        files = {
            "lifecycle": lifecycle(L),
            "debt": hbars([
                ("帳上債務" if zh else "Debt on balance sheets", 0.47, BLUE),
                ("算力承諾現值（8% 折現）" if zh else "PV of compute commitments (8%)", 1.66, ORANGE),
                ("經濟上的總義務" if zh else "Total economic obligation", 2.13, RED),
                ("對照：2007 年 3 月次貸餘額" if zh else "For scale: subprime, Mar 2007", 1.30, GREY)],
                0, 2.5, [0, 0.5, 1, 1.5, 2, 2.5], "兆美元；作者的模型（模型商、雲端大廠、上市新雲）" if zh else "$ trillion; the author's model (labs, hyperscalers, listed neoclouds)",
                "debt equivalent", l=230),
            "coverage": grouped(yrs, [("OpenAI", ORANGE, [88, 112, 203, 141, 103, 74]),
                                      ("Anthropic", BLUE, [50, 40, 61, 52, 42, 33])],
                                250, [0, 50, 100, 150, 200, 250],
                                "算力承諾 ÷ 計畫營收（%）；作者的模型" if zh else "Compute commitments ÷ planned revenue (%); the author's model",
                                "coverage ratio"),
            "openai-cost": grouped(yrs[1:], [("文章（五年合計 750）" if zh else "Essay (5-yr total 750)", GREY, [37, 132, 169, 201, 211]),
                                            ("我的模型（合計 807）" if zh else "My model (total 807)", ORANGE, [53.2, 141.7, 175.2, 208.7, 228.2])],
                                   250, [0, 50, 100, 150, 200, 250],
                                   "OpenAI 每年算力成本（十億美元）" if zh else "OpenAI annual compute cost ($bn)", "openai compute cost"),
            "gw": grouped(["2025", "2026", "2027", "2028", "2029"],
                          [("我的基準：每年新增上線 IT GW" if zh else "My base case: new IT GW per year", AQUA, [9.55, 19.29, 25.68, 29.47, 29.57])],
                          36, [0, 10, 20, 30],
                          "GW；年增 +102%、+33%、+15%、≈0%；證據比例 2027 年 0.47、2029 年 0.21（Wattonomics v0.3.9）" if zh else
                          "GW; growth +102%, +33%, +15%, ~0%; evidence share 0.47 in 2027, 0.21 in 2029 (Wattonomics v0.3.9)", "new GW"),
        }
        for k, v in files.items():
            (OUT / f"{k}-{L}.svg").write_text(v, encoding="utf-8")


if __name__ == "__main__":
    build()
    print("ok")
