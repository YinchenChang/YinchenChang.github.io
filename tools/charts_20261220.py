"""Charts for the 2026-12-20 essay (zh and en). Writes _includes/charts/2026-12-20/<name>-<lang>.svg.
Overseas names only (no Taiwan company appears in any chart).

Sources (company-models main, 2026-12-13 to 2026-12-20):
  - docs/reports/20261218_延後情境重算/{delay,persist}/*.json (nvidia, crdo, skhynix, samsung; Siliconomics v0.23)
  - docs/reports/20261219_延後情境重算_1218收盤/ (ter, wus; v0.24) and
    docs/reports/20261219_延後情境重算_14檔多方候選/ (kioxia, smci, innolight, eoptolink, victory_giant; v0.24;
    delay14.csv eps27_chg = FY2027 EPS change under the persistent-shortfall case)
  - siliconomics/docs/reports/20261218_v0.24_build.md (HBM market, section 4 target changes)
  - dell/docs/reports/20261219_dell_v0.3.0_3QFY27滾入.md (target bridge)
  - oracle/docs/reports/20261215_oracle_v0.6.0..., 20261219_oracle_v0.6.1..., 20261219_oracle_v0.6.2...
Run: python3 tools/charts_20261220.py
"""
from pathlib import Path

from charts_20261114 import AQUA, BLUE, INK, INK2, MUTED, ORANGE, axis, esc, grouped, svg, text, waterfall, hbars

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "_includes/charts/2026-12-20"
RED = "#c43b3a"
GREY = "#b9b7af"


def multibars(names, series, lo, hi, ticks, unit, label, l=170, fmt="{:+.1f}%", step=170):
    """Horizontal bars, several thin bars per name. series: (legend, color, values)."""
    W, r, t = 680, 64, 34
    k = len(series)
    bh, gap = 11, 12
    rowh = k * (bh + 2) + gap
    H = t + rowh * len(names) + 46
    sx = lambda v: l + (v - lo) / (hi - lo) * (W - l - r)
    o = []
    axis(o, sx, ticks, t, t + rowh * len(names), fmt=lambda v: f"{v:g}%")
    for j, (sn, col, _) in enumerate(series):
        o.append(f'<rect x="{l + j * step}" y="8" width="12" height="12" rx="2" fill="{col}"/>')
        o.append(text(l + j * step + 18, 18, sn, 12, INK2))
    for i, n in enumerate(names):
        y0 = t + gap / 2 + i * rowh
        o.append(text(l - 10, y0 + rowh / 2 - 2, n, 12, INK2, "end"))
        for j, (sn, col, vals) in enumerate(series):
            v = vals[i]
            y = y0 + j * (bh + 2)
            x0, x1 = sorted((sx(0), sx(v)))
            o.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{max(x1 - x0, 1.5):.1f}" height="{bh}" rx="2" fill="{col}"><title>{esc(n)} {esc(sn)}: {fmt.format(v)}</title></rect>')
            if v < 0:
                o.append(text(x0 - 4, y + bh - 1.5, fmt.format(v), 10.5, INK, "end"))
            else:
                o.append(text(x1 + 4, y + bh - 1.5, fmt.format(v), 10.5, INK))
    o.append(text(l, H - 8, unit, 11.5, MUTED))
    return svg(W, H, "".join(o), label)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {}
    for L in ("zh", "en"):
        z = L == "zh"
        # 1. Target change: one-year delay vs persistent shortfall (11 overseas names)
        names = (["NVIDIA", "Credo", "SK 海力士", "三星電子", "Teradyne", "Kioxia", "Supermicro",
                  "中際旭創", "新易盛", "勝宏科技", "滬電股份"] if z else
                 ["NVIDIA", "Credo", "SK hynix", "Samsung", "Teradyne", "Kioxia", "Supermicro",
                  "Innolight", "Eoptolink", "Victory Giant", "WUS"])
        delay = [-3.4, -3.5, -1.0, -0.6, -1.4, -3.1, -1.1, -1.7, -2.0, -1.7, -0.9]
        persist = [-14.9, -15.1, -2.5, -1.5, -8.4, -4.7, -9.5, -13.3, -14.4, -12.3, -11.6]
        files[f"delay-{L}"] = multibars(names, [
            ("只延後一年（2027 年 ×0.75）" if z else "One-year delay (2027 × 0.75)", BLUE, delay),
            ("持續偏低（2027–29 年 ×0.75）" if z else "Stays low (2027–29 × 0.75)", ORANGE, persist),
        ], -17, 1, [-15, -10, -5, 0],
            "%；目標價相對現行模型的變動，我的模型情境重算（12-18、12-19）" if z
            else "%; change in target price vs the current model, my scenario reruns (Dec 18–19)",
            "target change, delay vs persistent shortfall", l=120, step=240)
        # 2. FY2027 EPS vs target, persistent case, plus delay target
        n5 = (["中際旭創", "新易盛", "勝宏科技", "Supermicro", "Kioxia"] if z else
              ["Innolight", "Eoptolink", "Victory Giant", "Supermicro", "Kioxia"])
        files[f"eps-{L}"] = multibars(n5, [
            ("FY2027 每股盈餘" if z else "FY2027 EPS", RED, [-23.9, -24.9, -22.4, -13.7, -13.2]),
            ("目標價：持續偏低" if z else "Target: stays low", ORANGE, [-13.3, -14.4, -12.3, -9.5, -4.7]),
            ("目標價：只延後一年" if z else "Target: one-year delay", BLUE, [-1.7, -2.0, -1.7, -1.1, -3.1]),
        ], -28, 1, [-25, -20, -15, -10, -5, 0],
            "%；相對現行模型，我的模型情境重算（12-19）" if z else "%; vs the current model, my scenario reruns (Dec 19)",
            "EPS falls far more than target", l=120)
        # 3. HBM market before/after Siliconomics v0.24
        files[f"hbm-{L}"] = grouped(["2027", "2028", "2029"], [
            ("改前（v0.23）" if z else "Before (v0.23)", GREY, [153.3, 132.3, 146.7]),
            ("改後（v0.24）" if z else "After (v0.24)", BLUE, [170.3, 176.4, 176.0]),
        ], 200, [0, 50, 100, 150, 200],
            "十億美元；HBM 市場規模，我的模型（Siliconomics）" if z else "USD bn; HBM market size, my model (Siliconomics)",
            "HBM market before and after")
        # 4. Target changes from v0.24 (overseas)
        files[f"mem-{L}"] = hbars([
            ("SK 海力士" if z else "SK hynix", 9.65, AQUA),
            ("美光" if z else "Micron", 8.70, AQUA),
            ("三星電子" if z else "Samsung", 8.57, AQUA),
            ("Broadcom", 0.03, GREY),
            ("Marvell", -0.32, ORANGE),
            ("NVIDIA", -1.47, ORANGE),
            ("AMD", -3.49, RED),
        ], -5, 11, [-5, 0, 5, 10],
            "%；目標價變動，Siliconomics v0.23 → v0.24，同一收盤價，我的模型" if z
            else "%; target change, Siliconomics v0.23 → v0.24, same closing prices, my models",
            "memory price change: who gains, who pays", fmt="{:+.2f}%", l=130)
        # 5. Dell target bridge
        files[f"dell-{L}"] = waterfall([
            ("v0.2.9（12-18 收盤重算）" if z else "v0.2.9 (rerun at Dec 18 close)", 223.72, "start"),
            ("前三季實績、指引上修、份額校準" if z else "Q1–Q3 actuals, raised guide, share", 49.15, "delta"),
            ("資產負債表滾到 10 月底" if z else "Balance sheet rolled to Oct 30", -3.43, "delta"),
            ("v0.3.0", 269.44, "end"),
        ], 150, 300, [150, 200, 250, 300],
            "美元／股；我的模型加權目標價。現價 354.25（12-18）" if z else "USD per share; my weighted target. Price 354.25 (Dec 18)",
            "Dell target bridge", l=230)
        # 6. Oracle: target vs price
        files[f"orcl-{L}"] = waterfall([
            ("v0.5.6" , 63.94, "start"),
            ("v0.6.0 第二季新聞稿" if z else "v0.6.0 Q2 press release", -0.45, "delta"),
            ("v0.6.1 第二季 10-Q、換價" if z else "v0.6.1 Q2 10-Q, new price", -2.66, "delta"),
            ("v0.6.2 租賃負債補入" if z else "v0.6.2 lease liabilities", -0.37, "delta"),
            ("v0.6.2", 60.46, "end"),
        ], 55, 66, [55, 58, 61, 64],
            "美元／股；我的模型加權目標價。強力放空門檻 60.23（現價 120.46 × 0.5）" if z
            else "USD per share; my weighted target. Strong-short line 60.23 (price 120.46 × 0.5)",
            "Oracle target steps", l=230)
    for name, s in files.items():
        (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
    print("wrote", len(files), "charts to", OUT)


if __name__ == "__main__":
    build()
