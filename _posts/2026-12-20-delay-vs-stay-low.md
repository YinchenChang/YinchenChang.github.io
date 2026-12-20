---
layout: post
title: "I Cut 2027's New AI Capacity by a Quarter and My Targets Fell Only 1–3%. What Changed Ratings This Week Was Price"
date: 2026-12-20 10:54:00 +0800
lang: en
alt: /zh/writing/2026/12/delay-vs-stay-low/
permalink: /writing/2026/12/delay-vs-stay-low/
description: "This week I stress-tested my hardware models: what if new AI capacity in 2027 only matches 2026? If it is just a one-year delay, targets for 11 overseas names fall only 0.6% to 3.5%. If it stays low for three years, they fall up to 15%. I also explain why EPS can drop 20% while the target drops 2%, why I had 2028 DRAM prices falling too far, why pricier HBM pushed AMD to short, why Dell went from short back to neutral, and why Oracle's stock rose 22% after earnings while my target fell about 5%."
---

<p class="lede">The thing I cared about most this week was a stress test: if new AI capacity in 2027 does not grow at all and only matches 2026, how much do my hardware targets fall? Much less than I expected. With a one-year delay, targets for 11 overseas names fall only 0.6% to 3.5%; only if volumes stay low for three straight years do they fall by around 15%. That matters because it says my models barely react to volume arriving a year late and react a lot to volume that never comes back, and it forces me to admit that most of my valuation sits in 2028 and later. In the same week, the things that actually changed ratings were prices: memory prices, and stock prices that jumped in a single week.</p>

<div class="keypoints" markdown="1">
**Key points**

- Delay case (2027 industry volume × 0.75, back on the original path from 2028): targets for 11 overseas names fall 0.6%–3.5%. Stays-low case (2027–2029 all × 0.75): they fall 1.5%–15.1%.
- With 2027 volume at 0.75×, FY2027 EPS for the optical-module and PCB names falls 22%–25%, yet with only a one-year delay their targets fall just 1.7%–2.0%.
- I had the 2028 average price of standard DRAM at −47%. This week I moved it to about −19.5% based on newer independent sources. My 2028 HBM market goes from $132.3bn to $176.4bn, and targets for SK hynix, Samsung and Micron rise about 9% each.
- Pricier HBM is a cost for the buyers: AMD's target falls 3.5% and it crosses from neutral to short.
- Dell raised its full-year guidance and my target goes from $223.72 to $269.44, short → neutral. Oracle's stock rose 22% after earnings while my target fell from $63.49 to $60.46.
</div>

## 1. A one-year delay barely moves my targets; volume that never comes back is what hurts

My conclusion: in my models, "delayed" and "stays low" are very different things. The damage from a delay is mostly less than a quarter of the damage from staying low.

Here is the setup. My upstream model, Wattonomics, puts new AI capacity coming online worldwide in 2027 at about 25.7 GW (GW here is the IT power capacity of data centers, used as a measure of compute scale). I multiply 2027 industry volume by 0.75139, which makes 2027's additions exactly equal to 2026's, so zero growth. "Delay" puts 2028 and 2029 back on the original path; "stays low" applies 0.75 to all three years. Both cases change only industry volume, not any company assumption, rating or published model.

{% include charts/2026-12-20/delay-en.svg %}
<p class="chart-note">Blue is the one-year delay, almost all within −3.5%. Orange is three low years: the connectivity, optical and PCB names drop past −12%, while the two memory makers barely move.</p>

Think of a rental building that is handed over a year late. You lose that year's rent, but decades of rent are still ahead, so the building loses only a small slice of its value. If it can only ever be three-quarters let, that is when the value really drops. The analogy has a gap: AI hardware product cycles are short, so a year late can mean a generation missed, and the lost year may not be made up.

On ratings, the one-year delay moves only two names down a notch (Credo strong buy → buy, Victory Giant buy → neutral). Staying low moves Teradyne, Innolight, Eoptolink and Victory Giant to neutral, and WUS from strong buy to buy. SK hynix and Samsung are almost untouched, because their profits are driven by memory prices, not by AI compute volume. So the first layer of this week's story: my models can absorb volume that arrives late.

## 2. EPS falls 20% and the target falls 2%: this is what I trust least

My view: "can absorb" in the last section is not all good news. It also tells me most of my target depends on profits from 2028 on.

{% include charts/2026-12-20/eps-en.svg %}
<p class="chart-note">Red is FY2027 EPS in the stays-low case, down 13%–25%. Blue is the target under a one-year delay, down only 1%–3%. The gap is how much the valuation leans on later years.</p>

Take Innolight. In my current base case 93% of its FY2027 revenue comes from AI, so 2027 volume at 0.75× cuts FY2027 EPS by 23.9%, yet with only a one-year delay the target falls just 1.7%. My target is a weighted mix of a DCF (discounted cash flow) and peer multiples. In the DCF, 2027 is one year among many, plus a terminal value, so a one-year hole gets diluted. I have not broken this down company by company yet, so treat it as a directional read.

Two more reasons keep me from reading this too optimistically. First, the delay case assumes 2028 snaps fully back to the original path, which is generous. Second, the case only changes industry volume, not peer multiples. In a real zero-growth year, peer stock prices and multiples usually fall too, and the peer-multiple half of my weighting does not capture that. So I take the conservative reading: treat the stays-low column as closer to the floor of a real stress case, rather than looking only at the one-year delay.

Supporting evidence came the same week. On December 16 the upstream layer cut its base deployment for 2028 and 2029 by 4.7% and 8.1%. In the 66-company target table downstream, 56 targets fell, by 0.22% to 3.12%, with a median of only 1.53%. Volume went down and targets barely moved, which matches the stress test, and matches what worries me.

## 3. I had 2028 DRAM prices falling too far

My judgment: memory is the one place this week where my own assumption was wrong and fixing it moved targets noticeably.

I was wrong on the 2028 price path for standard DRAM (memory other than HBM). I had used sources from around July 2026, before long-term contracts were signed in volume, and set the 2028 average at −47%. While updating my Micron model this week I found it clashed with the company's view. The company is an interested party, so I only used its view as a cross-check and based the change on newer independent sources: Omdia's −12% for 2028 (December 15) and Goldman Sachs at −19% for SK hynix and about −20% for Samsung. The 2028 average is now about −19.5%, with the decline running into 2029 (about −19%).

| Item (my model) | Before | After |
|---|---|---|
| Standard DRAM average price, 2027 | +26% | +29% |
| Standard DRAM average price, 2028 | −47% | about −19.5% |
| Standard DRAM average price, 2029 | −3% | about −19% |
| HBM price growth, 2027 | +80% | +100% |
| HBM price, 2028 / 2029 | −25% / 0% | −10% / −10% |

{% include charts/2026-12-20/hbm-en.svg %}
<p class="chart-note">Grey is before, blue is after. 2028 moves the most: the HBM market goes from $132.3bn to $176.4bn.</p>

The 2027 HBM market goes from $153.3bn to $170.3bn. Only price changed; shipped bits stay at 5.83 EB (one EB is a million TB). Micron says the 2027 HBM industry will be close to $200bn. With my bit shipments, getting there would take price growth of +135%, above every independent source, so I did not move toward the company's number. Most of the remaining gap is the 2026 base (my model $55.2bn, Goldman $60bn), which I plan to check against earnings.

The result: SK hynix target +9.65% and Samsung +8.57%, both still strong buy. Micron +8.70% but still short, because the share price is above even my optimistic case. I am keeping the counter-evidence on file: GF Securities and Bernstein still have 2028 at about −50%, and using them would put the three memory targets back where they were. Back to the main thread: what moved ratings was price, not volume.

## 4. Pricier HBM is a cost for whoever buys it: AMD crosses to short

My view: the memory revision is mostly a transfer. Part of what memory makers gain is paid by GPU makers.

{% include charts/2026-12-20/mem-en.svg %}
<p class="chart-note">Same closing prices, only memory prices changed: the three memory makers rise about 9%, and HBM buyers AMD and NVIDIA fall.</p>

Each AMD MI450 uses 432 GB of HBM. My model assumes AMD absorbs half of a price rise and passes half on to its selling price (the 0.5 is an assumption without hard evidence). That cuts 2028 EPS from $12.73 to $12.06, lowers the target by 3.49%, and moves the upside from −22.8% to −25.5%, just past the −25% short line. This is a mechanical crossing less than one point past the line, and I do not read it as a new view on AMD. When prices then moved to the December 18 close, AMD was up 22% from December 11, the upside widened to −33%, and only then did the short look stable. NVIDIA falls only 1.47%, because HBM is a smaller share of its costs than of AMD's.

## 5. Dell: the company raised guidance, and my model went from short back to neutral

My conclusion: Dell is one of the few rating changes this week driven by the company's actual results, and my earlier assumption was wrong.

After its third quarter, Dell raised full-year guidance: revenue $192bn → $202bn, AI servers $74bn → $78bn, non-GAAP EPS $25.50 → $29.68. Third-quarter AI server revenue was $22.0bn, up 291% year on year; the infrastructure group (ISG) operating margin was 17.0%, and the AI backlog at quarter end was $132.3bn (company reported). I had assumed a higher AI mix would push ISG margin down to 13.5%. The third quarter disproved that.

{% include charts/2026-12-20/dell-en.svg %}
<p class="chart-note">Operations and guidance add +49.15, rolling the balance sheet to October takes off only 3.43; the target rises 20%.</p>

My model raises base FY2028 EPS from $26.30 to $31.60, and the weighted target from $223.72 to $269.44. Against the December 18 close of $354.25, upside is −23.9% and the rating moves short → neutral. Why not bullish yet: backing out the fourth quarter from full-year guidance gives AI server revenue of about $23.4bn, only 6% above the third quarter, and fourth-quarter EPS guidance of $8.40 is below the third quarter's $9.45. Growth is not re-accelerating. In a week of rating changes driven mostly by stock prices, Dell is one of the few driven by the company's own results.

## 6. Oracle: the stock rose 22% after earnings and my target fell about 5%

My judgment: Oracle's rating did not change this week, but it is now only $0.23 away from strong short, and what pushed it there is mainly the stock price, not my model.

{% include charts/2026-12-20/orcl-en.svg %}
<p class="chart-note">Three small versions take $3.48 off the target. The biggest step is the actual costs and construction in progress from the Q2 10-Q.</p>

After Oracle's second quarter, the stock went from $98.60 (December 14, before earnings) to $120.46 (December 18). Over the same days I rolled in the press release, the 10-Q and the lease notes in three steps, and the weighted target went $63.94 → $63.49 → $60.83 → $60.46. The decline comes mostly from two actuals: unallocated expenses in the quarter were $4.17bn against my estimate of $3.51bn, and construction in progress was $48.8bn against my estimate of $54.9bn, meaning more spending has already started depreciating. The 10-Q also showed finance lease liabilities up $1.33bn, which my model treats as debt, worth about $0.43 a share.

The funding picture the company disclosed did not improve: first-half capex of $59.3bn against operating cash flow of $29.5bn, which works out to free cash flow of −$29.8bn. Lease commitments not yet started fell from $288bn to $263bn, and RPO (remaining performance obligations, signed contract value not yet recognized) fell from $664bn to $638bn. Upside is −49.8% and the strong-short line is −50%, so a further rise of about 0.5% in the stock would cross it. Like AMD in section 4, it is price that pushed the rating to the line, which ties back to this week's main thread.

## 7. This week's rating changes: of 11 overseas names, 8 were mainly driven by price

My view: there were many rating changes this week, but most of them are not me changing my mind. Stocks simply rose a lot between December 11 and 18.

| Company | Price change | Target change | Rating | Main cause |
|---|---|---|---|---|
| Anthropic | +27.5% | 0% | Short → strong short | Price |
| Astera Labs | +28.6% | +14.0% | Short → strong short | Price |
| Ibiden | +12.0% | −3.0% | Short → strong short | Price |
| AMD | +22.0% | +5.8% | Neutral → short | Price + HBM cost (section 4) |
| Cerebras | +35.3% | +15.8% | Neutral → short | Price |
| Advantest | +14.8% | +6.1% | Neutral → short | Price |
| Kioxia | +10.0% | +2.1% | Strong buy → buy | Price |
| Credo | +15.9% | +14.2% | Strong buy → buy | Earnings roll-in + price |
| GlobalFoundries | +8.7% | +9.9% | Short → neutral | Peer prices lifting multiples |
| Dell | +17.8% | +25.4% | Short → neutral | Results and guidance (section 5) |
| ABB | +0.4% | +3.7% | Short → neutral | Model update |

(Targets and ratings are my model readings. Prices are the Dec 11 → Dec 18 close, ABB Dec 17. Target changes include multiples lifted by higher peer prices.)

One name was added this week: WUS (002463, substrates and PCBs), with a first-version rating of strong buy. I read first versions conservatively, and it is also one of the names that drops a notch in section 1's stays-low case. Taken together, this week's rating table supports the main thread too: volume scenarios move little, and price is the main actor.

## What I'm watching next

- **SK hynix and Samsung 4Q26 results (expected in late January 2027, based on past timing).** I will use their HBM revenue to back out the 2026 HBM market base. If it comes in clearly above my $55.2bn, close to Goldman's $60bn, I will change my view and raise the 2027 market, which lifts the three memory targets again.
- **NAND prices in 2028.** My model still uses Bernstein's July figure of −68.8% for 2028 NAND, and as with DRAM this week, newer sources conflict with it. I will collect independent NAND sources next; if most land around −20%, I will change my view and raise Kioxia's and SanDisk's targets.
- **Dell's fourth-quarter results (expected in late February 2027, based on past timing).** Guidance implies fourth-quarter AI server revenue of about $23.4bn. If the actual number is clearly higher, growth is re-accelerating, and I will change my view that Dell is only neutral.

Each company's model and data are on the [AI Investment Maps]({{ '/map/' | relative_url }}).

*Figures come from my own models (2026-12-13 to 12-20: AI compute map v0.6.80–v0.6.84, Siliconomics v0.23–v0.24, Wattonomics v0.4.0–v0.4.1, delay-scenario reruns of Dec 18 and 19, Oracle v0.6.0–v0.6.2, Dell v0.3.0). They are internal research, not an independent source. Dell and Oracle actuals and guidance come from company filings, press releases and the 10-Q; outside memory price forecasts come from research firms such as Omdia and Goldman Sachs. Research notes, not investment advice.*
