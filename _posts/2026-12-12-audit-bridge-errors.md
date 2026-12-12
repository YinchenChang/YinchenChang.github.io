---
layout: post
title: "An Outside Audit Changed 55 of My Valuations. Most Moved Less Than 1%, and the Big Errors All Sat in the Step From Enterprise Value to Per-Share Value"
date: 2026-12-12 10:54:00 +0800
lang: en
alt: /zh/writing/2026/12/audit-bridge-errors/
permalink: /writing/2026/12/audit-bridge-errors/
description: "This week I finished having another AI model audit my stock models one by one. Across all 20 batches, 55 of the 79 companies on my compute map had their model value changed. The median change was only 0.43%, but the three names that moved more than 5% (Anthropic, TOWA, Nebius) all went wrong in the same place: the bridge from enterprise value, through debt and investments, to a per-share number. I also explain why CoreWeave was dragged by a peer's correction, why Tokyo Electron changed rating on a 1.75% move, and what OpenAI's third quarter means for my model."
---

<p class="lede">The thing I cared about most this week was the result of an outside audit. I had another AI model (Gemini) check my stock models company by company, and the last of the 20 batches was handled this week. Of the 79 companies on my compute map, 55 had their model value changed. That sounds like a lot, but the median change was 0.43%. What I care about are the few large ones: the three that moved more than 5% all went wrong in the most mechanical-looking piece of accounting, the step that turns enterprise value into value per share, while their forecasts held up. Put simply, the parts I spend the most time on held up, and the part I assumed was safe did not.</p>

<div class="keypoints" markdown="1">
**Key points**

- With closing prices unchanged, 55 model values moved. 40 of them moved less than 1%, and only 3 moved more than 5%.
- The biggest was Anthropic (−8.85%). I had missed about 1.56 billion shares from Amazon's rollover convertible notes, so the share count went from 16.42 billion to 18.01 billion.
- The same kind of bridge error showed up again in new models: all four physical-AI models added this week failed independent review for treating a peer P/E as an enterprise-value multiple.
- CoreWeave's own fixes added 6.0%, and then a correction to its peer Nebius took off 8.5%. Tokyo Electron moved only 1.75% and still crossed from short to neutral.
- OpenAI's third-quarter revenue was about $10bn (press reports). I estimate the full year at about $34.9bn, 2% above my model, but my model puts the enterprise share at 63% against reported roughly 50%.
</div>

## 1. 55 models changed, but 40 of them by less than 1%

My conclusion: the audit barely moved valuations on average. Its value was in catching a handful of large errors.

The audit covered the part of each model that goes from enterprise value to value per share: net cash, debt, non-operating investments, the share count used for valuation, and dividends. I compared the map just before the audit started (after the December 5 price update) with the map after the last batch (December 7). Closing prices were the same on both dates, so every difference comes from model fixes.

{% include charts/2026-12-12/dist-en.svg %}
<p class="chart-note">Most bars sit below 1%. The one to look at is the red bar at the bottom: three companies.</p>

Of the 79 companies, 24 did not change at all and 55 did. The median absolute change was 0.43% (0.29% for the 37 overseas names alone). Changes of that size mostly come from making conventions consistent, such as using debt principal rather than carrying value, or using the most recent dividend actually paid. These fixes make the models more consistent, but they do not change my view of any company. The three in the next section are the ones that matter.

## 2. The three names that moved more than 5% all went wrong between enterprise value and per-share value

My read: these three large corrections share one thing. All three were bridge errors; the forecasts themselves were left alone.

"Bridge" is what I call this step. A DCF or a peer multiple gives an enterprise value. You add cash and non-operating investments, subtract debt and minority interests, and get equity value. Then you divide by the share count. It is a bit like selling a house: the sale price is the enterprise value, but what the owners take home is the price minus the mortgage plus anything they can carry out, split among however many co-owners there are. The analogy only goes so far, because a company's number of "co-owners" keeps changing as convertible notes and employee stock convert.

{% include charts/2026-12-12/bridge-en.svg %}
<p class="chart-note">The top row is the four steps from enterprise value to value per share. The red boxes below mark where each of the three went wrong.</p>

{% include charts/2026-12-12/movers-en.svg %}
<p class="chart-note">Only the ten overseas names that moved 1.5% or more. The three in red moved more than 5%, all because of the bridge.</p>

| Company | Model value per share (before → after) | Change | What went wrong |
|---|---|---|---|
| Anthropic | $83.84 → $76.42 | −8.85% | Missed 1,563,617,444 shares from Amazon's rollover convertible notes |
| TOWA | ¥1,372.99 → ¥1,272.79 | −7.30% | ¥13.96bn of "other investments" had unclear composition; now excluded |
| Nebius | $11.80 → $11.18 | −5.28% | Debt now at accreted convertible principal plus term-loan principal; SAFE and minority interest deducted; unvested RSUs added |

(All figures are my model readings. Closing prices were the same before and after the audit.)

Anthropic is where my own error was clearest. I was wrong to count only the 277 million shares converted at the IPO. The reason: Amazon chose not to waive its 12% ownership cap, so the rest of its note principal became rollover notes that convert automatically each quarter after listing, within the cap. My model said the notes "convert at IPO." The company's S-1/A amendment No. 2 lists those 1.56 billion shares as an adjustment in its share table. I now treat them as converted, because the current price is 17.6 times the conversion price, deep in the money. The valuation share count rises from 16.418 billion to 18.013 billion, which matches the fully diluted total in the company's own table.

TOWA is a different case. The number itself was right; the mistake was treating a line item of unknown composition as a fully realizable investment. I could not find a filing that splits out the securities inside it, so I took the more conservative route and excluded the whole amount. The cost is that if most of it really is investments, I am now undervaluing the company. This ties back to the main point: the biggest corrections were all on the bridge, and on bridge judgment calls I now lean toward counting less.

## 3. The same mistake showed up again in new models: peer P/E used as an enterprise-value multiple

My view: when the same error keeps recurring, it means my modeling process has been missing a fixed check on the bridge.

This week the physical-AI map added models for Xiaomi, Luxshare, Panasonic and Uber. All four were reviewed by someone who did not build them, and all four failed or passed only with conditions, for the same reason. The sum-of-the-parts valuation multiplied a peer P/E, which is an equity multiple, by after-tax operating profit and called the result enterprise value, then added or subtracted net cash on top. A P/E already includes the peers' net-cash effect, so adding net cash again counts it twice. The same review found the identical problem in two older models, Sony and Hyundai Motor; both were rebuilt with peer EV to after-tax operating profit, and their ratings did not change.

Hyundai Motor's model keeps a comparison case. If I kept the P/E and simply dropped the company's own net cash, the weighted target would be ₩233,369, 7.4% below the corrected ₩252,014. Both versions are neutral. So this fix did not change a rating, but it shows that one convention error can recur across different builders and different batches. That is the main point again: the bridge needs a fixed check, not the memory of whoever builds the model.

## 4. CoreWeave's own fixes raised its value, and its peer's correction pulled it back down

My conclusion: most of CoreWeave's net −3.0% change had nothing to do with CoreWeave.

{% include charts/2026-12-12/crwv-en.svg %}
<p class="chart-note">Blue is the start and end. Green is CoreWeave's own fixes. Orange is the effect passed through from the correction to its peer Nebius.</p>

The first step (v5.0.7) fixed CoreWeave's own bridge: the share count now uses period-end shares from the 10-Q cover plus RSUs and options, and debt uses principal. Model value rose from $32.33 to $34.28. The second step (v5.0.8) mostly came from restating its peer Nebius's net debt. Nebius's multiple fell from 5.51x to about 5.30x, CoreWeave's peer valuation fell with it, and model value ended at $31.36.

This is the same thing I wrote about in software last week: when a company has only a few peers, any one peer's restatement flows straight into everyone else. This time I moved both companies to the same convention and published them together, so CoreWeave would not sit at an in-between value where it had been fixed and its peer had not.

## 5. Four map ratings crossed a band this week, and only one was because of the audit

My read: rating changes mostly reflect share prices. The audit caused just one, and that company was sitting right on the line.

| Company | Map rating | Model value per share | Close (before audit → now) | Upside | Why it crossed |
|---|---|---|---|---|---|
| Tokyo Electron | Short → Neutral | ¥6,369 → ¥6,481 | ¥8,536 (unchanged) | −25.4% → −24.1% | Audit: non-operating investments added; dividend set to last paid year |
| Anthropic | Neutral → Short | $83.84 → $76.42 | $88.91 → $126.00 | −5.7% → −39.3% | Mainly the share price, +41.7%; the audit alone gives −14.0%, still neutral |
| MiniMax | Neutral → Short | HK$113.53 → HK$113.60 | HK$102.40 → HK$155.40 | +10.9% → −26.9% | Share price, +51.8% |
| WhiteFiber | Funding shortfall → Neutral | $10.35 → $10.25 | $6.35 → $10.03 | +63.0% → +2.2% | Share price, +58%; the funding gate still fails, but the gate only overrides buy-side ratings |

(Rating bands: upside of ±25% and ±50%. "Now" means the December 4 close. All figures are my model readings.)

Tokyo Electron moved only 1.75% and still crossed, because it was 0.4 percentage points from the −25% line. I read that kind of change as "sitting on the line," not as a change of view.

One more thing that is easy to misread: after the audit, Meta's model value went from $697.93 to $709.96. The model page shows Buy, but the map still shows Neutral. The model page uses the model-date close of $560.84 on November 20 (upside +26.6%); the map uses the latest close of $625.70 (upside +13.5%). Both are correct; they just use different dates. This ties back to the main point: a rating is value divided by price, and the audit only changed the numerator.

## 6. OpenAI is behind its own internal targets, but still slightly ahead of my model

My conclusion: my model's total is roughly right, but the mix is wrong. I have the enterprise side too high.

OpenAI does not publish financial statements. According to a WSJ report on December 11 citing internal documents, and the CFO's interview on November 10, OpenAI's third-quarter revenue was about $10bn ($9.9–10.05bn), annualized revenue at the end of November was about $50bn, and enterprise was about half of third-quarter revenue. The report also says the fourth quarter could come in up to 20% below the internal target, with enterprise products 42% behind their quarterly target. These are secondhand sources from parties with a stake, so I use them only as a cross-check and do not change the model's base case.

{% include charts/2026-12-12/oai-en.svg %}
<p class="chart-note">My model (blue) is about $0.7bn below my estimate of actuals (orange), and both are below the management target (grey).</p>

My $34.9bn full-year estimate is the first three quarters of actuals plus a fourth quarter projected from end-November annualized revenue (about $12.5bn for the quarter, assuming December grows 3% month on month, with a range of 0% to 6%). My model has $34.2bn, $0.7bn or 2.0% lower, inside my 5% check threshold, so the base case stays. The management target is about $36.0bn, $1.1bn above my estimate.

The problem is the mix. My model puts the 2026 enterprise share at about 63%; the reported third-quarter figure is about 50%, 13 points lower (full year versus one quarter, so not quite like for like). In other words, the total is close because the consumer side was stronger than I thought, which offset my overestimate on enterprise. I am not comfortable with being right that way, and I plan to recalibrate the mix once fourth-quarter figures come out.

## 7. Eleven new overseas models this week, most of them rated neutral

Besides the audit, I added a batch of models this week: 7 in AI software and 4 in physical AI. The compute map also added two Taiwan names (WPG Holdings and Kaori Heat Treatment).

| Company | Map | Weighted target | Price (date) | Upside | Rating |
|---|---|---|---|---|---|
| Intuit | Software AI | $403.28 | 276.65 (Dec 4) | +45.8% | Buy |
| Nexon | Software AI | ¥3,684 | 3,236 (Dec 4) | +13.9% | Neutral |
| Atlassian | Software AI | $122.31 | 136.45 (Dec 4) | −10.4% | Neutral |
| Nintendo | Software AI | ¥7,555 | 8,641 (Dec 4) | −12.6% | Neutral |
| Bandai Namco | Software AI | ¥5,733 | 7,135 (Dec 4) | −19.6% | Neutral |
| RELX | Software AI | $32.04 | 41.98 (Dec 4) | −23.7% | Neutral |
| Workday | Software AI | $117.35 | 173.52 (Dec 4) | −32.4% | Short |
| Panasonic | Physical AI | ¥3,033 | 2,687 (Nov 20) | +12.9% | Neutral |
| Xiaomi | Physical AI | HK$23.93 | 27.64 (Nov 20) | −13.4% | Neutral |
| Uber | Physical AI | $46.95 | 63.47 (Nov 20) | −26.0% | Short |
| Luxshare | Physical AI | ¥24.10 (CNY) | 45.70 (Nov 20) | −47.3% | Short |

(All are first versions, v0.1, and all figures are my model readings.)

I read first versions conservatively. Xiaomi, Luxshare and Panasonic are sum-of-the-parts valuations whose ratings are driven mainly by their non-AI businesses, so they say little about their AI operations. Uber's short rating is only 1 point past the −25% line. None of these models has been through the kind of company-by-company audit described above, and section 3 shows where first versions most often go wrong.

## What I'm watching next

- **The audit of the new models.** The 11 new overseas models and 2 Taiwan models have not been audited yet. I'll look at how much their bridges change. If another correction exceeds 5% and the cause is again shares or debt, I'll change my view: this is a process problem, and every model build needs a fixed bridge check rather than relying on an audit after the fact.
- **OpenAI's fourth quarter.** OpenAI does not publish financial statements, so fourth-quarter figures (the quarter ends December 31, 2026) will surface in early 2027 at the earliest, through press reports or company interviews. If the full-year enterprise share is still around 50%, I'll change my view and recalibrate the model's enterprise share downward, checking the consumer subscriber assumption at the same time.
- **The next price update for Tokyo Electron and Uber.** Both are within 1 point of the ±25% line. If Tokyo Electron goes back to short after the update, I'll read these two weeks as price noise. If it crosses back and forth twice with no new results, I'll change my view and add a buffer zone around the rating bands.

Models and data for each company are on the [AI investment maps]({{ '/map/' | relative_url }}).

*Figures come from my own models (December 5 to 12, 2026: AI compute map v0.6.62–v0.6.75 and the audited company model versions, physical-AI map v0.8, AI software batch 3 v0.1, OpenAI cash model v0.6.7). They are internal research, not an independent source. Anthropic's share count comes from its S-1/A; OpenAI's third-quarter figures come from press reports and the CFO's interview; other company figures come from filings and earnings calls. Research notes, not investment advice.*
