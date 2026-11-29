---
layout: post
title: "Someone Compared AI Compute Contracts to Subprime. I Buy the Timeline, Not the Crisis"
date: 2026-11-29 21:28:00 +0800
lang: en
alt: /zh/writing/2026/11/teaser-period-reading/
permalink: /writing/2026/11/teaser-period-reading/
description: "Notes on Groundbreaker's \"The Teaser Period.\" The essay argues that compute contracts signed in 2025-26 start billing in full in 2027-28. I checked it against my own models: OpenAI's compute costs match within about 8% over five years, and the pressure years line up at 2027-28. Anthropic doesn't match: the essay has 61% of revenue, I get 118%. I'm borrowing the timeline, not the crisis-scale conclusion."
---

<p class="lede">This week I read a long essay from August that has been passed around a lot lately: Groundbreaker's "The Teaser Period: Why the AI Boom Is Hitting a Reset Wall." It compares AI compute contracts to the 2006 teaser-rate mortgage: almost nothing to pay at signing, then the bill jumps two or three years later. What I cared about was whether my own models could check it. In short, the timing matches, the OpenAI numbers match, and the Anthropic numbers don't. I'll borrow the essay's timeline, but not the crisis scale it implies.</p>

<div class="keypoints" markdown="1">
**Key points**

- The essay doesn't say AI is useless. It says payment dates were fixed at signing while revenue wasn't. Contracted but unrecognized orders at the four big US clouds total about $2.3 trillion, a figure I checked.
- The author treats non-cancellable compute commitments as debt: $0.47tn on balance sheets plus $1.66tn present value of commitments gives $2.13tn of economic obligation, 4.5 times the reported debt.
- OpenAI matches: the essay has 2026-30 compute costs of $750bn, my model $807bn, about 8% apart. The essay puts external funding needs at $400-500bn; I get $443bn.
- Anthropic doesn't: compute as a share of 2027 revenue is 61% in the essay and 118% in my model. Both conclude it needs no new outside money, for different reasons.
- I'm borrowing three things: a commencement schedule, debt-adjusted leverage, and a renegotiation scenario. I'm not borrowing the 2008-style crisis conclusion or the unsourced numbers.
</div>

## 1. The essay's core: the billing dates were printed at signing

This is an essay about financing structure, not technology. It asks one thing: when the bills arrive in 2027-28, can they be paid?

Start with the mechanism. The author uses an illustrative contract: $12bn, ten years, take-or-pay (you pay whether you use the capacity or not). On signing day the seller books the full $12bn as backlog. The buyer has received no service, records no expense and discloses nothing. For the next two or three years, while the data center is built, the buyer pays almost nothing. On the day the power comes on, payments jump to $1.2bn a year, used or not.

{% include charts/2026-11-29/lifecycle-en.svg %}
<p class="chart-note">Buyer payments under the illustrative contract. Payments are near zero during the build (yellow) and jump to the full amount on the start date.</p>

That's the teaser-rate mortgage: low payments for two years, the best-looking data of the cycle, and a reset date written into the contract from day one. With heavy signing in 2025-26 and a 24-36 month build, commencements bunch up in 2027-28. The analogy is loose, and the author says so: GPUs aren't houses, and these contracts haven't been sliced and repackaged the way mortgage securities were.

The order book itself is verifiable. I checked the four companies' Q2 2026 disclosures:

| Company | Contracted, unrecognized orders (RPO/backlog, $bn) |
|---|---|
| Microsoft | 678 |
| Oracle | 638 |
| Google Cloud | 514 |
| AWS | 496 |
| Total | about 2,300 |

The essay says about $1 trillion of that comes from OpenAI and Anthropic, without a source. Put another way, the orders are real, but what backs them has shifted from customers' operating cash flow to customers' ability to keep raising money. That's the thread of the whole essay.

## 2. Take-or-pay is debt: $0.47tn on the books, $2.13tn in substance

I agree that long contracts should be read as debt, but these figures come from the author's model, not from disclosures.

The author takes the disclosed non-cancellable commitments of model labs, hyperscalers and listed neoclouds, discounts them at 8%, and gets $1.66tn. Add $0.47tn of reported debt and the total is $2.13tn, 4.5 times what's on balance sheets.

{% include charts/2026-11-29/debt-en.svg %}
<p class="chart-note">Reported debt vs total economic obligation across the AI supply chain. The red bar is 4.5 times the blue one and longer than the subprime stock in March 2007 (grey).</p>

Why don't we normally see it? The essay gives three reasons and I think all three hold. Sellers must disclose backlog; buyers have no matching duty. OpenAI and Anthropic don't file regular reports, so their commitments have to be pieced together from counterparties' announcements. And the contracts are written as service agreements rather than leases, so they stay off balance sheets. Put simply, "backlog" has changed meaning: from many customers paying for what they use, to two loss-making companies paying a fixed amount for capacity that isn't built yet.

My reservation: $2.13tn rests on a single discount rate. It looks precise, but it's sensitive to that 8%. That's why I borrow the method and not the number.

## 3. The author's two labs: OpenAI is stretched, Anthropic is the control group

Same kind of contract, same commencement window. The outcome depends on commitments relative to revenue.

{% include charts/2026-11-29/coverage-en.svg %}
<p class="chart-note">Compute commitments ÷ planned revenue, from the author's model. The year to look at is 2027: OpenAI 203%, Anthropic 61%.</p>

Even on OpenAI management's own revenue plan, 2027 compute commitments are twice revenue, before salaries and research. The author estimates that breaking even in 2027 would need revenue to compound at 217% a year from 2025, and that five years of external funding needs come to $400-500bn. Add up labs, hyperscalers and neoclouds, and the contract notional moving into full billing is $732bn in 2027 and $820bn in 2028, about $2.4tn over 2026-29.

One caution: notional isn't what gets paid each year. It's the total value of contracts that start billing in that year. The author says this is not a default forecast but a schedule of when the question "can this be paid?" gets asked. I think that's the most useful part of the essay.

## 4. I checked it against my own models: OpenAI matches

Built independently, the two estimates of OpenAI's compute cost are about 8% apart over five years, moving in the same direction.

My OpenAI cash model works differently from the essay. The essay adds up announced supplier contracts one by one; I work down from revenue, compute needs and financing. Here's how they compare:

{% include charts/2026-11-29/openai-cost-en.svg %}
<p class="chart-note">OpenAI's annual compute cost: the essay in grey, my model in orange. The two are close every year, with mine slightly higher.</p>

| Item | Essay | My model | How I read it |
|---|---|---|---|
| OpenAI 2027 compute ÷ revenue | 203% | 259% | Same direction; my revenue is more conservative ($54.8bn vs about $65bn on management's plan) |
| OpenAI external funding need (through 2030) | $400-500bn | $443bn | Inside the range; I've already netted out $87bn raised in 2026 |
| Non-cancellable commitments | $665bn | $665bn | Same number (as of 2026-03-31, unaudited, second-hand) |

My read: two very different methods landing on the same order of magnitude makes the result more credible. To be clear, though, both sides take the $665bn from the same second-hand source, so that line isn't an independent check.

## 5. Anthropic doesn't match: the essay says 61%, I get 118%

This is the biggest gap, and I won't cite the essay's 61%.

My Anthropic cash model puts 2027 compute cost at $104.9bn, against about $65bn in the essay. As a share of revenue, that's 118% versus 61%. Most of the gap is on the cost side, and the two use different definitions and data dates. I haven't broken it down far enough to say who's right.

Interestingly, both reach the same conclusion: Anthropic doesn't need new outside money. The reasons differ. The essay says revenue covers compute. My model gets through on money already raised in 2026, with cash at its lowest point still at $142.2bn. That assumption includes the model's estimate of IPO proceeds, part of $191.2bn of 2026 equity inflows, and it's my weakest link. If the IPO actually raised clearly less than the model assumes, my conclusion would flip from "doesn't need it" to "does."

So this one goes on my reconciliation to-do list, not into an argument for or against the essay. It's still part of the thread: one schedule, two labs in very different positions.

## 6. The pressure years match, but we're looking at different things

The essay watches signed contracts come due; I watch how much still has to be built each year. Both point to 2027-28.

My market-wide model (Wattonomics) doesn't look at contracts. It looks at physical capacity: how many GW of IT capacity come online each year, what that costs, and who can pay for it.

{% include charts/2026-11-29/gw-en.svg %}
<p class="chart-note">New IT GW coming online each year in my base case. Growth keeps slowing: doubling in 2026, only 15% by 2028.</p>

In that model, the combined new financing still needed by 11 major players is $394.8bn in 2027 and $256.3bn in 2028, with none needed from 2029. The peak years match the essay. The difference is after 2029: the essay counts only signed contracts, so its wall falls away naturally; I forecast about 30 GW of new capacity a year continuing, so the question doesn't go away on its own.

I should also be honest that the evidence share behind my 2027 figure is only 0.47, and 0.21 for 2029, meaning more than half rests on assumptions. The matching timing reassures me somewhat, but neither side is looking at actuals.

## 7. What I'll borrow and what I won't

The essay fills in what I lacked, a liability schedule. My models fill in what it lacks, physical units and ranges.

| | What | Why |
|---|---|---|
| Borrow | A commencement-wall table | My market model's memo already lists $1.32tn of signed, not-yet-started commitments across six companies; it only needs start years |
| Borrow | Show "reported debt + PV of commitments" in stock models | Treating take-or-pay as debt makes the leverage visible |
| Borrow | A renegotiation scenario for Oracle and CoreWeave | The essay thinks renegotiation and subleasing, not default, is the likeliest outcome |
| Borrow | A reminder to myself | Record backlog, sold-out capacity and revenue beats are all teaser-period data, not evidence of ability to pay |
| Don't borrow | A 2008-style crisis scale | No layers of securitized leverage; most counterparties have operating cash flow; notional isn't annual payment |
| Don't borrow | Unsourced numbers | For example the $1tn from two labs; the essay also gives OpenAI's commitments as both $1.4tn and $1.2tn without reconciling them |

I partly agree with the author's conclusion that no one has to default: quiet renegotiation plus subleasing could be enough to turn compute from scarce to oversupplied. But that's one possible path, not my base case. My view is that "AI demand is real" and "the financing structure gets tested in 2027-28" can both be true.

## What I'm watching next

- **The first big compute contract renegotiation.** I'll watch Oracle, Microsoft and CoreWeave's backlog disclosures and contract announcements. If one shows up as "capacity rescheduling" or usage-linked pricing, I'll change my view: discount their backlog and move the renegotiation scenario into the base case.
- **Whether 2027 campuses slip and sublease prices fall.** If commencements slip in the first half of 2027 or GPU sublease prices drop clearly, I'll change my view, call supply loose rather than tight, and cut 2027-28 new capacity.
- **The labs' revenue slope and funding terms.** If OpenAI's revenue keeps growing slower than its committed compute, or the next round comes on worse terms, I'll raise the external funding need from $443bn. For Anthropic I'll watch actual IPO proceeds; if they come in below the model's assumption, I'll recheck whether it needs new money.

Data and models for every company are on the [AI compute map]({{ '/map/' | relative_url }}).

*Source essay: Groundbreaker, "The Teaser Period: Why the AI Boom Is Hitting a Reset Wall," 2026-08-20. Most of its figures are the author's own model; the appendix contract tables are images, and I didn't check them line by line. My figures come from my own models (as of 2026-11-29: OpenAI cash model v0.6.6, Anthropic cash model v0.2.4, Tokenomics v22.0, Wattonomics v0.3.9, Siliconomics v0.22). This is internal research, not an independent source. The four companies' backlog is from their Q2 2026 disclosures. Research notes, not investment advice.*
