"""Charts for the 2026-12-12 essay (zh and en). Writes _includes/charts/2026-12-12/<name>-<lang>.svg.
Overseas names only in any chart that shows a company's value; the distribution chart counts all 55
changed models (Taiwan included) but shows no company or value.

Sources (company-models main, 2026-12-05 to 2026-12-12):
  - markets/invest_map/dist/data.json at b202afd5 (12-05 reprice, before audit batch 14) vs bf90c720
    (map v0.6.73, after the last audit batch): model value per share ('center'), 79 companies
  - markets/invest_map/README.md v0.6.64-v0.6.75 (causes; CoreWeave two steps v0.6.71 and v0.6.72)
  - anthropic/README.md v0.2.5, towa/README.md v0.3.9
  - openai/docs/reports/20261212_v0.6.7.md (R53-R61) and the v0.6.7 cash-model HTML section 3
Run: python3 tools/charts_20261212.py
"""
from pathlib import Path

from charts_20261114 import AQUA, BLUE, INK, INK2, ORANGE, flow, hbars, waterfall

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "_includes/charts/2026-12-12"
RED = "#c43b3a"
GREY = "#b9b7af"


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {}
    for L in ("zh", "en"):
        z = L == "zh"
        # 1. Distribution of absolute change in model value, 55 changed models
        files[f"dist-{L}"] = hbars([
            ("小於 0.1%" if z else "Under 0.1%", 12, BLUE),
            ("0.1%–0.5%", 18, BLUE),
            ("0.5%–1%", 10, BLUE),
            ("1%–2%", 7, AQUA),
            ("2%–5%", 5, ORANGE),
            ("5% 以上" if z else "5% or more", 3, RED),
        ], 0, 20, [0, 5, 10, 15, 20],
            "家數；模型每股價值變動的絕對值，稽核前（12-05）對稽核後（12-07），收盤價相同" if z
            else "Number of models; absolute change in model value per share, before (Dec 5) vs after (Dec 7) the audit, same closing prices",
            "distribution of audit changes", fmt="{:.0f}", l=150)
        # 2. Overseas names that moved 1.5% or more
        files[f"movers-{L}"] = hbars([
            ("Anthropic", -8.85, RED),
            ("TOWA", -7.30, RED),
            ("Nebius", -5.28, RED),
            ("Cerebras", 3.37, AQUA),
            ("CoreWeave", -2.99, ORANGE),
            ("韓美半導體" if z else "Hanmi Semiconductor", 2.11, AQUA),
            ("Lumentum", -1.78, ORANGE),
            ("東京威力科創" if z else "Tokyo Electron", 1.75, AQUA),
            ("Meta", 1.72, AQUA),
            ("Ibiden", -1.62, ORANGE),
        ], -12.5, 5, [-10, -5, 0, 5],
            "%；模型每股價值的變動，稽核前對稽核後，我的模型" if z else "%; change in model value per share, before vs after the audit, my models",
            "largest overseas changes", fmt="{:+.2f}%", l=170)
        # 3. Bridge from enterprise value to value per share
        if z:
            boxes = [(10, 70, 130, 64, "#e4effc", INK, ["企業價值", "DCF 或同業倍數"]),
                     (180, 70, 150, 64, "#fff4d6", INK, ["＋現金、非營業投資", "－債務、租賃、少數股權"]),
                     (370, 70, 120, 64, "#e4effc", INK, ["股權價值", ""]),
                     (530, 70, 140, 64, BLUE, "#fff", ["每股價值", "÷ 評價用股數"]),
                     (180, 168, 150, 56, "#fbe3e1", INK, ["TOWA、Nebius", "錯在這一格"]),
                     (530, 168, 140, 56, "#fbe3e1", INK, ["Anthropic", "錯在這一格"])]
        else:
            boxes = [(10, 70, 130, 64, "#e4effc", INK, ["Enterprise value", "DCF or peer multiple"]),
                     (180, 70, 150, 64, "#fff4d6", INK, ["+ cash, investments", "− debt, leases, NCI"]),
                     (370, 70, 120, 64, "#e4effc", INK, ["Equity value", ""]),
                     (530, 70, 140, 64, BLUE, "#fff", ["Value per share", "÷ share count"]),
                     (180, 168, 150, 56, "#fbe3e1", INK, ["TOWA, Nebius", "went wrong here"]),
                     (530, 168, 140, 56, "#fbe3e1", INK, ["Anthropic", "went wrong here"])]
        arrows = [(140, 102, 178, 102, ""), (330, 102, 368, 102, ""), (490, 102, 528, 102, ""),
                  (255, 166, 255, 136, ""), (600, 166, 600, 136, "")]
        files[f"bridge-{L}"] = flow(boxes, arrows, "enterprise value to per-share bridge", H=240)
        # 4. CoreWeave: own fix up, peer fix down
        files[f"crwv-{L}"] = waterfall([
            ("稽核前" if z else "Before audit", 32.33, "start"),
            ("自身修正：股數、債務本金" if z else "Own fixes: shares, debt principal", 1.95, "delta"),
            ("同業 Nebius 口徑修正" if z else "Peer Nebius restated", -2.92, "delta"),
            ("稽核後" if z else "After audit", 31.36, "end"),
        ], 0, 40, [0, 10, 20, 30, 40],
            "美元／股；我的模型每股價值，v5.0.6 → v5.0.7 → v5.0.8" if z else "USD per share; my model value, v5.0.6 → v5.0.7 → v5.0.8",
            "CoreWeave two-step change", l=230)
        # 5. OpenAI full-year 2026 revenue: my model vs my estimate of actuals vs management target
        files[f"oai-{L}"] = hbars([
            ("我的模型（基準）" if z else "My model (base)", 34.20, BLUE),
            ("我推估的全年實績" if z else "My estimate of actuals", 34.90, ORANGE),
            ("管理層目標" if z else "Management target", 36.00, GREY),
        ], 30, 37, [30, 32, 34, 36], "十億美元；2026 全年營收。黃底是推估區間 34.4–35.3" if z
            else "USD bn; full-year 2026 revenue. Shaded band is the estimate range, 34.4–35.3",
            "OpenAI 2026 revenue", band=(34.43, 35.33, "推估區間" if z else "Estimate range"), l=170, zero=30)
    for name, s in files.items():
        (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
    print("wrote", len(files), "charts to", OUT)


if __name__ == "__main__":
    build()
