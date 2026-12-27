"""Charts for the 2026-12-27 essay (zh and en). Writes _includes/charts/2026-12-27/<name>-<lang>.svg.
Overseas names only (no Taiwan company appears in any chart).

Sources (company-models main, 2026-12-20 to 2026-12-27):
  - siliconomics/docs/reports/20261226_v0.26_build.md (units, 2027 gap table, baseline GW)
  - wattonomics/docs/reports/20261226_v0.5.0_總檢查.md (evidence share v0.4.2 -> v0.5.0)
  - oracle/README.md v0.7.0 and v0.7.1 (cumulative target steps)
  - physical_ai/lines/humanoid/README.md v0.5 and the Robonomics page (payback cases)
  - innolight/README.md v0.5 and markets/invest_map/dist/data.json v0.6.101 (target steps)
Run: python3 tools/charts_20261227.py
"""
from pathlib import Path

from charts_20261114 import AQUA, BLUE, INK, INK2, ORANGE, flow, grouped, hbars, waterfall

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "_includes/charts/2026-12-27"
RED = "#c43b3a"
GREY = "#b9b7af"
PALE = "#f3f1ea"


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {}
    for L in ("zh", "en"):
        z = L == "zh"
        # 1. Made vs sold vs online: 2026 NVIDIA packages (million)
        files[f"made-sold-{L}"] = flow([
            (10, 70, 185, 84, BLUE, "#ffffff",
             ["做出來（封裝產出）", "760 萬顆", "我原本用這個"] if z else ["Made (packaged)", "7.60m units", "what I used before"]),
            (247, 70, 185, 84, AQUA, "#ffffff",
             ["賣出去（認列營收）", "681 萬顆", "現在改用這個"] if z else ["Sold (revenue booked)", "6.81m units", "what I use now"]),
            (484, 70, 185, 84, PALE, INK,
             ["機房上線", "約晚 4.5 個月", "延遲是我的假設"] if z else ["Online in a data center", "about 4.5 months later", "the lag is my assumption"]),
            (120, 192, 200, 44, PALE, INK,
             ["差 79 萬顆", "可能是在製品與庫存"] if z else ["Gap: 0.79m units", "may be work in progress"]),
        ], [(195, 112, 247, 112, ""), (432, 112, 484, 112, ""), (220, 192, 220, 158, "")],
            "2026 NVIDIA packages: made, sold, online", H=250)
        # 2. Baseline deployment GW before / after
        files[f"baseline-{L}"] = grouped(["2026", "2027", "2028", "2029"], [
            ("改前（v0.25）" if z else "Before (v0.25)", GREY, [23.4, 30.5, 34.5, 33.5]),
            ("改後（v0.26）" if z else "After (v0.26)", BLUE, [20.2, 27.8, 28.9, 25.9]),
        ], 40, [0, 10, 20, 30, 40],
            "GW；每年 AI 新增部署量，不含中國，我的模型（Siliconomics）" if z
            else "GW; AI capacity deployed per year, excluding China, my model (Siliconomics)",
            "baseline AI deployment before and after")
        # 3. 2027 gap decomposition, data-center side -> chip side
        files[f"gap27-{L}"] = waterfall([
            ("從機房支出算" if z else "Counted from data centers", 22.61, "start"),
            ("AMD 每顆成本抓太高" if z else "AMD cost per chip too high", 0.8, "delta"),
            ("漏算 Anthropic 直購 TPU" if z else "Anthropic's direct TPUs missed", 0.64, "delta"),
            ("買方支出低於指引或共識" if z else "Buyer capex below guidance", 0.3, "delta"),
            ("每顆功耗與機房損耗" if z else "Power per chip, site losses", 0.3, "delta"),
            ("汰換舊機、已出貨未上線" if z else "Replacement; shipped, not online", 0.34, "delta"),
            ("解釋不了的" if z else "Not explained", 5.94, "delta"),
            ("從晶片出貨算" if z else "Counted from chips", 30.93, "end"),
        ], 20, 32, [20, 23, 26, 29, 32],
            "GW；2027 年，不含中國，各項取中間估計。橫軸從 20 開始" if z
            else "GW; 2027, excluding China, middle estimate for each item. Axis starts at 20",
            "2027 gap between chip count and data-center count", l=215)
        # 4. Evidence share
        files[f"evidence-{L}"] = grouped(["2026", "2027", "2028", "2029", "2030"], [
            ("改前（v0.4.2）" if z else "Before (v0.4.2)", GREY, [85.8, 47.2, 52.2, 23.2, 23.4]),
            ("改後（v0.5.0）" if z else "After (v0.5.0)", ORANGE, [61.8, 31.0, 34.3, 7.9, 7.7]),
        ], 100, [0, 25, 50, 75, 100],
            "%；當年新增 GW 中有具名站點或已公布資本支出支撐的比例，含中國，我的模型" if z
            else "%; share of each year's new GW backed by a named site or reported capex, incl. China, my model",
            "evidence share before and after")
        # 5. Oracle target steps
        files[f"orcl-{L}"] = waterfall([
            ("舊模型（12-23 收盤）" if z else "Old model (Dec 23 close)", 59.83, "start"),
            ("四項口徑與成本修正" if z else "Four scope and cost fixes", -3.15, "delta"),
            ("合約價改用自己的訂單" if z else "Contract price from own orders", 41.42, "delta"),
            ("同業倍數、客戶自備硬體" if z else "Peer multiple, customer hardware", 1.98, "delta"),
            ("換成 12-24 收盤" if z else "Dec 24 close", 0.95, "delta"),
            ("補上漏記的設備款" if z else "Missing equipment spend", -3.22, "delta"),
            ("現在的模型" if z else "Current model", 97.81, "end"),
        ], 50, 110, [50, 65, 80, 95, 110],
            "美元／股；我的模型加權目標價。現價 120.04（12-24）。橫軸從 50 開始" if z
            else "USD per share; my weighted target. Price 120.04 (Dec 24). Axis starts at 50",
            "Oracle target steps", l=215)
        # 6. Humanoid payback
        files[f"humanoid-{L}"] = hbars([
            ("改前：2026 年假設" if z else "Before: 2026 assumptions", 4.0, GREY),
            ("改後：2026 年假設" if z else "After: 2026 assumptions", 18.2, RED),
            ("改後，但生產力 30% → 50%" if z else "After, productivity 30% → 50%", 4.8, ORANGE),
            ("2028 年，只有降價" if z else "2028, price cuts only", 8.4, ORANGE),
            ("2028 年，只有效率改善" if z else "2028, efficiency gains only", 4.8, ORANGE),
            ("2028 年，兩件事都做到" if z else "2028, both at once", 2.9, AQUA),
        ], 0, 20, [0, 3, 5, 10, 15, 20],
            "年；取代一名美國倉儲工人的回本期，我的模型。門檻是 3 年" if z
            else "Years to replace one US warehouse worker; my model. Threshold: 3",
            "humanoid robot payback", l=215, fmt="{:.1f}")
        # 7. Innolight target steps
        files[f"innolight-{L}"] = waterfall([
            ("舊模型（12-23 收盤）" if z else "Old model (Dec 23 close)", 592.61, "start"),
            ("同業倍數與時點更正" if z else "Peer multiple and timing fixes", -85.30, "delta"),
            ("光模組量下修、換收盤價" if z else "Fewer optical modules, new close", -96.02, "delta"),
            ("現在的模型" if z else "Current model", 411.29, "end"),
        ], 300, 650, [300, 400, 500, 600],
            "人民幣／股；我的模型加權目標價。現價 361.74（12-25）。橫軸從 300 開始" if z
            else "CNY per share; my weighted target. Price 361.74 (Dec 25). Axis starts at 300",
            "Innolight target steps", l=215)
    for name, s in files.items():
        (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
    print("wrote", len(files), "charts to", OUT)


if __name__ == "__main__":
    build()
