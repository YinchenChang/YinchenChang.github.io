---
layout: post
title: "My DCF and Peer Valuations for Software Stocks Are 7x Apart, and Stock Comp Explains Only a Small Slice"
date: 2026-12-05 10:52:00 +0800
lang: en
alt: /zh/writing/2026/12/stock-comp-explains-little/
permalink: /writing/2026/12/stock-comp-explains-little/
description: "This week I re-ran all 30 of my AI software stock models. For fast-growing software names, my DCF comes out at one-tenth to one-seventh of the peer-multiple valuation, and I had assumed stock-based compensation was the culprit. After fixing how I treat it, CrowdStrike's weighted target lands between $77 and $90 whatever I do with stock comp. I also correct a sampling mistake of my own, and explain why three of this week's four rating changes had nothing to do with the companies themselves."
---

<p class="lede">This week I repriced and recalculated all 30 of my AI software stock models. What I cared about most was an old problem: for fast-growing software stocks, the DCF (discounting future cash flows back to today) and the peer comparison (applying peers' price-to-sales multiples) often sit seven or more times apart, and I'd always assumed stock-based compensation was to blame. This week I fixed the stock comp treatment until I was satisfied with it, and it closed only a small part of the gap. Put simply, the rest of the gap is the market paying for growth after 2032, and no accounting adjustment makes that go away.</p>

<div class="keypoints" markdown="1">
**Key points**

- For Datadog, CrowdStrike and Zscaler, my DCF target is only 10% to 13% of the peer-comparison target (a 7.6x to 10x gap).
- Five of my models still had stock comp above 15% of revenue in 2032, the highest being CrowdStrike at 24.3%. I let it converge to 11.5% by 2037, and CrowdStrike's DCF enterprise value turned positive in all three scenarios.
- But whether it converges to 8%, 11.5% or 15%, CrowdStrike's weighted target only moves between $80.32 and $82.88. Even adding stock comp back entirely gives $90.11, against a price of $239.25.
- My earlier "mature peer" sample was skewed and told me 11.5% was too high. Using SEC filings for nine mature software companies, the median is 9.6%, and 11.5% sits inside the middle half.
- Four ratings changed this week. For three of them, the cause was peers' share prices or the stock's own price, not anything at the company.
</div>

## 1. Same company, two valuations 7 to 10 times apart

My conclusion: for fast-growing software, the two methods aren't measuring the same thing, so the gap itself isn't an error. But I need to know where it comes from.

My software models weight the two methods equally. The DCF runs to 2032 and then adds a terminal value; the peer comparison takes the peers' median P/S and applies a historical relative multiple. After this week's repricing, here are the readings for three high-growth names:

{% include charts/2026-12-05/dcf-comp-en.svg %}
<p class="chart-note">The blue DCF bars are far below the orange comparable bars, and the grey price is above most of the comparables. Look at the ratio between blue and orange.</p>

| Company | DCF target | Comparable target | Comparable ÷ DCF | Price (Dec 2) |
|---|---|---|---|---|
| Datadog | 21.40 | 162.91 | 7.6x | 188.00 |
| CrowdStrike | 14.85 | 148.35 | 10.0x | 239.25 |
| Zscaler | 44.41 | 339.36 | 7.6x | 264.94 |

(US$ per share; all readings from my v0.3 models.)

With a gap that size, the weighted target is basically half the comparable, and the DCF just drags it down. So the first thing I wanted to understand was why the DCF is so low.

## 2. Stock comp pushed the DCF to near zero, until I added a convergence period

The first suspect was stock comp, and it does matter: in five of my models, stock comp was still above 15% of revenue in the final forecast year.

Stock comp is pay that companies hand out in shares instead of cash. My DCF treats it as an expense, because shareholders get diluted and that's a real cost. The trouble is that if a model still has it above 20% of revenue in 2032, operating margin is close to zero and the terminal value goes with it.

{% include charts/2026-12-05/sbc2032-en.svg %}
<p class="chart-note">The red line at 15% is my check threshold; the blue line at 11.5% is the convergence target. All five sit to the right of the red line.</p>

What I measured: Cloudflare, Zscaler and Snowflake had 2032 operating margins of only 0.8%, 3.5% and 2.9%, and each had at least one scenario with a negative DCF enterprise value. In plain terms, the model was saying these companies would never make money, while the same model had their 2032 revenue still growing 10% to 14%. Those two things don't fit together.

So I added an extension period: from 2033 to 2037, stock comp falls in a straight line from its 2032 level to 11.5% of revenue, and stays there. For CrowdStrike, all three scenarios' DCF enterprise values turned positive ($9.25bn in the base case), and the DCF target rose from $5.30 to $14.85.

That fixed a contradiction inside the model. It didn't yet touch the 10x gap, which is the next section.

## 3. Whatever I do with stock comp, the weighted target lands between $77 and $90

This is what changed my mind this week: how I treat stock comp matters much less to the conclusion than I'd assumed.

I ran CrowdStrike's full model under five treatments:

{% include charts/2026-12-05/crwd-sbc-en.svg %}
<p class="chart-note">The five bars are nearly the same length, and all of them are far from the comparable (orange dashed) and the price (grey dashed).</p>

The most extreme option is to add stock comp back entirely, treating it as no cost at all. Even then, the DCF only rises from $14.85 to $31.87, still about a fifth of the $148.35 comparable. Of the $133.50 gap, stock comp explains at most $17, roughly one-eighth.

So what's the rest? My read is that the peer comparison implies the market expects these companies to keep growing fast well beyond 2032, while my DCF brings growth back to a steady rate in 2032. Think of it like an orchard: the DCF counts the fruit for the first seven years, while the peer comparison looks at what neighboring orchards sold for, and those buyers were pricing twenty years of harvest. The analogy only goes so far: an orchard has land underneath it, and a software company whose growth stops has nothing comparable to fall back on.

I'm taking the conservative side. I won't stretch the DCF's high-growth period to shrink the gap, because that would mean using the market's answer to rewrite my own assumptions. The cost is that these names will show Sell or Strong Sell in my models for a long time, and the market can disagree with me for a long time. That's the thread of this week: the gap is real, it just isn't an accounting problem.

## 4. My mistake: I used too few, too skewed peers as the "mature" benchmark

I nearly changed the 11.5% target midweek, then realized the problem was my comparison sample.

On December 2 I first looked for mature peers among the companies I already model. Five US and European names came out at 1.6% to 8.5%, and four Asia-Pacific IT services names at 0.9% to 2.8%. It looked like 11.5% was higher than every mature peer I had, so the target seemed too loose.

I was wrong because that sample was simply the companies I already cover, not a set chosen to measure mature software. Four of the nine were Asia-Pacific IT services firms, where stock comp is low to begin with. On December 3 I wrote the criteria down first and then measured from SEC filings: latest full fiscal year revenue growth below 15%, positive GAAP operating income, and revenue above $2bn. Nine of 16 candidates qualified:

{% include charts/2026-12-05/mature-en.svg %}
<p class="chart-note">The grey dashed line is the nine-company median of 9.6%; the red dashed line is my 11.5%. Mine sits a little above the median but well inside the middle half.</p>

The median is 9.6%, the middle half runs from 8.6% to 15.6%, and the simple average is 11.0%. So here's the change: I'm keeping 11.5%, because it's within a reasonable range, and being a bit above the median means I'm estimating these companies' long-run costs a little conservatively. I no longer say it's "higher than every mature peer." The direction also supports convergence: five of the nine have fallen over the past three years, Zoom from 23.4% to 15.6% and DocuSign from 22.3% to 19.3%.

The weak spot, plainly: these numbers come from a single independent source (SEC filings), because my second source was blocked, and I found employer payroll tax on stock comp for only three companies. So this section shows 11.5% is defensible, not that it's right. It ties back to the thread: section 3 already showed the convergence target barely moves the result.

## 5. Four ratings changed this week; for three, the company had nothing to do with it

After the full repricing, four ratings crossed a band. Breaking each change down step by step, only Salesforce moved because of its own new results. The other three moved because of peers' prices or the stock's own price.

| Company | Rating change | Weighted target (US$) | Upside | Step that caused it |
|---|---|---|---|---|
| Snowflake | Strong Sell → Sell | 193.08 | −35.4% | Peer median P/S 9.36 → 14.38 (peers' shares rose) |
| Datadog | Sell → Strong Sell | 92.16 | −51.0% | Peer median P/S 9.05 → 7.84 |
| Zscaler | Neutral → Sell | 191.89 | −27.6% | Its own price rose 10.6%; target moved only +1.8% |
| Salesforce | Sell → Neutral | 144.56 | −24.85% | New results: after its accelerated buyback settled, valuation share count 852.0M → 822.0M |

(Rating bands at ±25% and ±50% upside. All readings from my models.)

Why does a move in peers flip a rating? Because half the weighted target comes from the peer comparison, and the peer comparison scales directly with the peers' median P/S.

{% include charts/2026-12-05/flow-en.svg %}
<p class="chart-note">The transmission path from left to right. The weak link is the second box: with only five to eight peers, the median is often a single company.</p>

Datadog is the clearest case. Its five peers trade at 19.38, 43.27, 7.84, 6.52 and 4.55 times sales, so the 7.84 median is MongoDB alone. If MongoDB's share price moves, Datadog's rating can change while nothing has happened at Datadog. My view is that these changes should be read as "the market repriced the whole peer group," not "this company got better or worse." It's the same thread: for these names, the rating mostly reflects the peer-comparison half.

## 6. Salesforce is 0.15 points from the line, and I can't tell Sell from Neutral

Salesforce is the only company this week that changed rating on new results, but only just, and I don't treat the upgrade as a signal.

Salesforce reported its fiscal 2027 third quarter on December 2. With it rolled in, my weighted target is $144.56, upside −24.85%, just $0.28 from the −25% line. The share count did it: after an accelerated share repurchase (paying a bank up front and receiving the shares in stages) settled, the valuation share count fell by 30 million. Working backwards, 1.6 million more shares (0.2%) would put it back at Sell. Of the 71 single and combined sensitivity cases I ran, 28 come out Sell and 43 Neutral. On current evidence, I can't distinguish the two.

Something else makes judging harder: AI revenue disclosure is going away. This quarter Salesforce didn't disclose annual recurring revenue for Agentforce, its AI agent product, and reported a new usage metric instead. Microsoft didn't update Copilot seat counts for the September 2026 quarter, and Accenture has already said it will stop breaking out AI figures. I'm measuring AI adoption, and the company numbers I can use directly are shrinking, so I'll lean more on indirect indicators. It's the same thread: with fewer company numbers, valuations get pulled around more by peer multiples.

## What I'm watching next

- **Salesforce's Q3 10-Q and its Q4 results (around February 2027).** My December 3 model doesn't yet include the Q3 10-Q (it's usually filed a few days after results). I'll check the cover share count and Q4 actuals; if the confirmed valuation share count is above about 824 million, I'll change my view and put the rating back to Sell.
- **The next annual reports from mature peers.** Workday, Zoom and DocuSign close their fiscal years at the end of January, with annual reports expected around March 2027. If their stock comp keeps falling toward or below 9% of revenue, I'll change my view and lower the convergence target from 11.5%.
- **Peer medians at the next repricing.** If names with only five to eight peers, like Datadog and Snowflake, flip ratings again with no news at the company, I'll change my view: the peer comparison is too fragile as built, and I'd need a wider peer set or a flag on ratings that are driven by peer pricing.

Models and data for the hardware side are on the [AI compute map]({{ '/map/' | relative_url }}).

*Figures come from my own models (AI software stock models v0.2.3 to v0.4 dated 2026-12-02 to 12-03, and two stock-comp measurements dated 12-02 and 12-03). This is internal research, not an independent source. Mature software companies' revenue and stock comp come from their 10-K/20-F filings; Salesforce's quarterly figures come from its December 2 earnings release. Research notes, not investment advice.*
