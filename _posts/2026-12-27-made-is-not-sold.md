---
layout: post
title: "I Counted Chips Made as Chips Sold, and Overstated 2026 AI Capacity by 3 GW"
date: 2026-12-27 10:54:50 +0800
lang: en
alt: /zh/writing/2026/12/made-is-not-sold/
permalink: /writing/2026/12/made-is-not-sold/
description: "This week I went back through my own models, and the big mistakes were nearly all the same kind: using a number that looks like the one I need but is a different thing. Swapping chips made for chips sold cuts my 2026 AI deployment from 23.4 to 20.2 GW. For 2027, counting from chips and counting from data centers differ by 8.3 GW, and I can explain only 2.4. A borrowed contract price had me calling Oracle a short. The wrong wage and a missing labor cost turned an 18-year humanoid robot payback into 4 years."
---

<p class="lede">What I cared about most this week was my own books. I rechecked the models at the bottom of my stack from scratch, and the big mistakes I found were nearly all the same kind: I was missing a number, used one that looked similar, and over time forgot it was a different thing. The largest was counting the NVIDIA chips that were made as chips that were sold, which overstated 2026 AI deployment by about 3 GW. This matters because these numbers sit at the very top of the chain, so an error there flows into dozens of company models.</p>

<div class="keypoints" markdown="1">
**Key points**

- 2026 AI deployment goes from 23.4 to 20.2 GW, because I moved NVIDIA units from 7.60 million made to 6.81 million booked as revenue.
- For 2027, counting from chips gives 30.9 GW and counting from data centers gives 22.6 GW. I can explain only 2.4 of the 8.3 GW gap. My baseline is now 27.8 GW, a reasonable default rather than a proven number.
- Last week I wrote that Oracle was "only $0.23 away from strong short." A borrowed contract price was holding that short up. Using Oracle's own orders, my target goes from $60.46 to $97.81 and the rating becomes neutral.
- Payback on a humanoid robot replacing one US warehouse worker goes from 4.0 to 18.2 years.
- Ratings changed for 16 non-Taiwan companies: 11 mainly because I changed the model, 5 mainly because stock prices moved.
</div>

## 1. Made is not sold: 2026 AI deployment is 3 GW lower

My conclusion: I had been overstating 2026 AI deployment all along, and it now drops from 23.4 to 20.2 GW (GW is the IT power capacity of data centers, used here as a measure of compute scale).

I was wrong to work out NVIDIA's deployment from 7.60 million packaged units, a broker estimate of production. The check is simple. If all 7.60 million had been sold, NVIDIA's data center revenue would be about $476bn. The company's reported first three quarters plus its fourth-quarter guidance, converted to calendar 2026, come to only about $373.1bn, so I was 28% too high. I ran a version of this check in November, got an overstatement of only 11.9%, saw that it was inside my 15% tolerance, and let it pass. This time I worked backward from booked revenue, which gives 6.81 million units.

{% include charts/2026-12-27/made-sold-en.svg %}
<p class="chart-note">Look at the two boxes on the left: the missing 0.79 million units have not become NVIDIA revenue yet, so they cannot already be running in a data center.</p>

Think of a shoe factory that makes 7.6 million pairs and sells 6.81 million. The rest are on the line or in the warehouse, so you cannot say 7.6 million more pairs are out on the street. It is only an analogy: with chips, "work in progress" may be stuck in packaging or testing, which does not mean it is unsellable. NVIDIA reported that work-in-progress inventory rose by about $9bn over the first three quarters. I convert that to roughly 0.4 to 1.45 million units, which is enough to explain the gap but does not prove it.

The later years come down too:

{% include charts/2026-12-27/baseline-en.svg %}
<p class="chart-note">All four years fall, 2029 the most. The 2028 and 2029 figures are rolled forward from the year before, so they are not new evidence.</p>

This is the week's main thread in its plainest form: production and shipments sound alike, and the work in progress between them is worth 3 GW.

## 2. The two counts for 2027 differ by 8.3 GW and I can explain only 2.4, so I took the middle

My view: I should stop pretending to know the answer for 2027. I used to take the higher, chip-side number. I now use 27.8 GW.

I have two ways to count the same year. Counting from chip shipments gives 30.9 GW. Counting from what companies spend on data centers gives 22.6 GW. I added up every cause I could think of, using the middle estimate for each, and got back only 2.4 GW:

{% include charts/2026-12-27/gap27-en.svg %}
<p class="chart-note">The five small blocks are what I can explain, 2.4 GW in total. The longest block, 5.9 GW, is what I cannot.</p>

Most of what remains comes down to one question: how many units NVIDIA will actually sell in 2027. From the company's talk of roughly 75% revenue growth in FY2028, I estimate 6.34 million. From buyers' capex budgets, I estimate 4.87 million. That difference is worth about 4.5 GW, and neither number has independent confirmation. The company has a reason to sound optimistic. The buyers' budgets are the same data behind my data-center count, so checking one against the other would be marking my own homework. I took half of each and use 5.61 million.

Packaging capacity and the supply of HBM (high-bandwidth memory) could both support more than 6.4 million units, but I treat them only as ceilings, because they show the chips can be made and say nothing about whether anyone buys them. That is the same lesson as section 1. My 27.8 GW is still about 15% above the data-center count after filling in what I had missed, and it sits at the top of the 22.8–28.0 GW range I get from four research houses' capex growth forecasts, so my bigger worry is that it is still too high.

(Last week I quoted 25.7 GW for 2027. That is a different ruler: worldwide including China, timed by when data centers come online, and it is 28.5 GW after this week's update. The figures in this section exclude China and are converted to chip-shipment timing and NVIDIA data-center cost, so the two cannot be compared directly.)

## 3. Only about three-tenths of 2027 has evidence behind it, and "enough money from 2029" does not hold

My judgment: I was too confident about everything from 2027 on, both the volume and the money.

Volume first. For each year's new GW I calculate an evidence share, the part backed by a named site or by reported capex. This week I took out several things that should not have counted: a third-party total for China, CoreWeave capacity I had filled in by interpolation, and a site reported to have issued a force majeure notice.

{% include charts/2026-12-27/evidence-en.svg %}
<p class="chart-note">Orange is after the change: 2027 falls from 47% to 31%, and 2029 onward is below 8%. The further out you go, the more it is my assumption and the less it is data.</p>

Now the money. I used to add up the cash flows of 11 companies and conclude there was "enough money from 2029." That uses Microsoft's spare cash to cover OpenAI's shortfall. It is like saying a family's savings add up to a positive number, so the one in debt must be able to pay. If I add up only the companies that are short, the picture is completely different:

| USD bn (my models) | 2027 | 2029 | 2030 |
|---|---|---|---|
| 11 companies combined, still to raise (negative = surplus) | 354 | −172 | −505 |
| Only the companies that are short | 376 | 170 | 163 |

OpenAI alone is $132bn of the $163bn in 2030. The weakest assumption is that each company's operating cash flow grows the way my models say. If it does not, the shortfalls get bigger. Back to the main thread: a total and its parts are another pair of numbers that look alike and mean different things.

## 4. Oracle: last week's short was held up by a borrowed number

I need to correct last week's essay directly. I wrote that Oracle was "only $0.23 away from strong short" and that mainly the stock price had pushed it there. The short itself did not stand up.

I had no data on Oracle's revenue per MW, so I took the IREN–Microsoft contract ($9.70m per MW per year) and applied it to all of Oracle's AI capacity. That was the mistake. I now use Oracle's own data. The company reports remaining performance obligations (signed contracts not yet recognized as revenue) of $638bn and roughly when they fall due. I take out non-AI contracts and the existing fleet, divide by my estimate of new capacity, and get $13.69m per MW per year for new contracts. The existing fleet works out at $9.68m, close to my old assumption. The error was applying it to the new contracts as well.

{% include charts/2026-12-27/orcl-en.svg %}
<p class="chart-note">Nearly the whole change is the longest bar: using Oracle's own orders for the contract price adds $41 a share.</p>

The same week I caught an error in the other direction. I had assumed part of FY2028's equipment would be paid for in FY2027, without checking whether FY2027's budget had room for it. After filling that in, my FY2028 capex estimate goes from $71.5bn to $94.9bn and the target loses a bit over $3. The missing amount is about $23bn, but the range is zero to $48bn, because the company does not disclose how much equipment is already on its books and not yet connected.

I end up at a target of $97.81 against a price of $120.04, upside of −18.5%, and a neutral rating. I would not read that as a bullish signal. If the contract price drops from $13.69m to below $13.16m, only 4% less, it goes back to short. This is the weakest assumption in the whole essay.

## 5. Humanoid robot payback is about 18 years; I had it at 4

My conclusion: on 2026 conditions, humanoid robots do not pay in a warehouse, and I had the math wrong.

I was comparing the robot with the average hourly cost of all US private-sector workers, $46.89. What it replaces is a warehouse worker, at $35.13. I had also left out the people watching the robots. Today's deployments have someone standing by to clear problems, and I assume one person per 10 robots. With downtime also raised from 15% to 25%, the yearly saving shrinks to almost nothing and payback jumps from 4.0 to 18.2 years.

{% include charts/2026-12-27/humanoid-en.svg %}
<p class="chart-note">Red is the corrected 18.2 years. Getting under my 3-year threshold (green) by 2028 takes lower prices and better efficiency together; either one alone is not enough.</p>

Don't take the 18 too literally. Because the yearly saving is close to zero, moving one assumption swings the answer a lot. If productivity goes from 30% to 50% of a worker's, payback is 4.8 years. At 15%, or with one person able to watch only 4 robots, it never pays back. These ratios are my assumptions, and no customer has published measured productivity across tasks. One outside data point: the CEO of warehouse operator GXO said in August that after 45 humanoid pilots the robots had not yet reached a return on investment and needed about two more years. Warehouse transport robots are much closer, with a baseline payback of 1.4 years in my model. This is the same mistake as Oracle: I borrowed a convenient number and forgot it described a different group of people.

## 6. All five names my stress test flagged last week were downgraded, but mostly not because of volume

My view: last week's stress test got the outcome right and the reason wrong.

I wrote that if AI capacity stayed low for three years, Teradyne, Innolight, Eoptolink and Victory Giant would fall to neutral and WUS would go from strong buy to buy. This week all five landed exactly there. But Eoptolink, Victory Giant and Teradyne were already neutral before I cut the deployment numbers, because I had corrected market share, expansion spending and stale peer multiples. Innolight is the clearest case where volume made the final push:

{% include charts/2026-12-27/innolight-en.svg %}
<p class="chart-note">The two steps are about the same size: first the stale peer multiple I had been using, then the cut to optical-module volume (that step also includes newer closing prices).</p>

For most companies, which deployment number I use makes no difference. Of 72 hardware names, 53 get the same rating under all three readings, 8 have no full test, and 11 change. These are the 6 non-Taiwan names that change:

| Company | Chip side (30.9 GW) | Baseline (27.8 GW) | Data-center side (23.2 GW) |
|---|---|---|---|
| SK hynix | Strong buy | Strong buy | Buy |
| Kioxia | Strong buy | Strong buy | Buy |
| WUS | Strong buy | Buy | Buy |
| Dell | Neutral | Short | Short |
| Marvell | Short | Short | Strong short |
| GlobalFoundries | Neutral | Neutral | Short |

So for these six I read the rating as "depends which count you believe" and would not use it alone as a direction.

## 7. This week's rating changes: 11 of 16 came from me changing the model

My view: last week most rating changes came from stock prices. This week it was the other way round, and most came from my own corrections.

| Company | Price change | Target change | Rating | Main reason |
|---|---|---|---|---|
| Oracle | −0.3% | +61.8% | Short → Neutral | Contract price from its own orders (section 4) |
| Anthropic | +1.3% | +19.3% | Strong short → Short | Peer stock prices; two model fixes cancel out |
| Zhipu | −7.7% | +109.2% | Strong short → Short | Peer comparison was one year too early |
| MiniMax | +66.7% | +107.8% | Short → Neutral | 2027 revenue and peer-comparison timing updated |
| AMD | −6.2% | +11.2% | Short → Neutral | 2027 now follows the company's November call |
| Lumentum | −8.5% | +18.0% | Short → Neutral | Added revenue I had not counted |
| Credo | −8.1% | −38.7% | Buy → Neutral | Peer earnings updated; risk of losing its largest customer added |
| Teradyne | −10.2% | −28.6% | Buy → Neutral | Market share now at second-half level |
| Innolight | −20.0% | −36.2% | Buy → Neutral | Peer multiple; fewer optical modules |
| Eoptolink | −20.8% | −44.5% | Buy → Neutral | Share from latest actuals; peer multiple |
| Victory Giant | −15.4% | −32.4% | Buy → Neutral | Expansion spending added; peer multiple |
| WUS | −18.5% | −25.8% | Strong buy → Buy | Peer earnings updated; lower 2029 demand |
| Applied Materials | −9.4% | +0.8% | Short → Neutral | Stock price |
| Marvell | −8.3% | +0.2% | Strong short → Short | Stock price |
| Kioxia | −8.1% | −4.6% | Buy → Strong buy | Stock price; only 0.5 points above the line |
| Dell | +4.4% | −0.9% | Neutral → Short | Stock price |

(Targets and ratings are my model readings. Price changes run from the December 18 close to the December 24 or 25 close; MiniMax starts from December 4. MiniMax and Zhipu are each other's peers in my models, so I have less confidence in those two.)

Anthropic shows best why I check both directions. Starting revenue from the company's own published figures added $31 a share. Making the peer multiple consistent took away $32. With only the first step it would have become neutral. With both, it is still a short. Had I stopped after step one, this table would have one more wrong rating in it.

I also added three companies this week: Qualcomm (short), Amphenol (short) and Celestica (neutral). All are first versions, and I read them cautiously. Overall, this table mostly reflects me correcting my books, which is the week's main thread.

## What I'm watching next

- **NVIDIA's full-year results and annual report (expected in late February 2027, based on past timing; I have not found an announced date).** I will look at what it says about FY2028 and at the yearly breakdown of its purchase commitments. If buyers also raise capex and both counts point above 6 million units, I will change my mind and move 2027 above 27.8 GW. If NVIDIA's growth talk falls below 75%, I will move it down.
- **Oracle's next quarterly results (expected in March 2027, based on past timing).** The company says customers will supply $45bn of their own hardware but has not said in which year. If the new order schedule puts my contract price below $13.16m per MW per year, I will change my mind and go back to short.
- **Measured humanoid productivity.** If a customer publishes results across several tasks at 50% or more of a worker's productivity, I will stop saying these robots are far from paying off.

Each company's model and data are on the [AI Investment Maps]({{ '/map/' | relative_url }}).

*Figures come from my own models (2026-12-20 to 12-27: AI compute map v0.6.85–v0.6.101, Siliconomics v0.25–v0.26, Wattonomics v0.4.2–v0.5.2, Oracle v0.7.0–v0.7.1, Anthropic v0.3.0–v0.3.1, humanoid unit economics v0.5). They are internal research, not an independent source. Figures for NVIDIA, Oracle and other companies come from company filings, 10-Qs and earnings calls. Research notes, not investment advice.*
