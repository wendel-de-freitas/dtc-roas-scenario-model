# Can paid media carry the target?

**A paid media ROAS scenario model for a DTC brand.**

A brand set an online revenue target of $600K and a paid media budget of $100K. Before approving the plan, leadership needed to know whether the budget could deliver the target on its own. It could not, unless the account held a 6.0x blended ROAS for a full year. This model made that visible in one chart and moved the conversation to the channels that had to close the gap.

**[Open the live calculator](https://wendel-de-freitas.github.io/dtc-roas-scenario-model/)** · **[More case studies](https://www.wendelfreitas.com/cases)**

[![Interactive ROAS scenario calculator](docs/calculator.png)](https://wendel-de-freitas.github.io/dtc-roas-scenario-model/)

## My role

I'm an e-commerce and growth marketer, not a developer. I framed the question, set the assumptions, read the result and made the recommendation. Claude wrote the model, the charts and the calculator from my brief.

| | |
|---|---|
| **My role** | Planning question, assumptions, analysis and recommendation |
| **How it was built** | I briefed, reviewed and directed. Claude wrote the code |
| **Data behind the original** | Shopify sales reports and Klaviyo campaign and flow reports, pulled through Claude connectors |
| **Status** | Public version with the brand anonymized and figures rounded |

## The answer

![What $100K of paid media returns at three blended ROAS levels](docs/scenarios.png)

| Scenario | Blended ROAS | Paid revenue | Gap to target | Share that must come from non-paid | Contribution after media |
|---|--:|--:|--:|--:|--:|
| **Conservative** | 2.8x | $280K | $320K | 53% | $82K |
| **Base** | 4.0x | $400K | $200K | 33% | $160K |
| **Stretch** | 6.0x | $600K | none | 0% | $290K |

Three things the table says:

1. **Paid media is profitable in every scenario.** Break-even is 1.54x at a 65% gross margin, so even the conservative case clears it.
2. **Profitable is not the same as sufficient.** At the base case, a third of the target has no channel assigned to it.
3. **The stretch case is a bet, not a plan.** A 6.0x blended ROAS needs a funnel weighted toward high-intent demand, which limits how much new audience the budget can reach.

## The recommendation

Keep the paid budget where it is and assign the gap to owned channels, each with its own number:

| Lever | Why it is the right place to look |
|---|---|
| **Lifecycle email** | Automated flows are the highest-margin revenue a store has. Check which ones are live and firing before anything else |
| **SMS** | An owned channel with no media cost, and often set up but never launched |
| **Ambassadors and creators** | Trusted content that can also run as paid social, which lifts paid efficiency as well |
| **Attribution** | If tagging is unreliable, every ROAS number in the plan is too. Verify it before moving budget |

## How the budget is paced

![Spend pacing by quarter and channel](docs/pacing.png)

Spend follows the product calendar: 26% in Q1, 34% in Q2, 22% in Q3 and 18% in Q4. Channel split is Meta 45%, Google 35% and TikTok 20%.

## Assumptions

Everything is driven by one file, [`model/assumptions.json`](model/assumptions.json). Change a value and every table and chart updates.

| Input | Value | Note |
|---|--:|---|
| Annual paid spend | $100,000 | Rounded |
| Online revenue target | $600,000 | Rounded |
| Average order value | $140 | Placeholder. Replace with store actuals |
| Gross margin | 65% | Placeholder. Replace with finance actuals |

Two limits to keep in mind. Cost per order treats every order as paid, so it is a floor. Blended ROAS hides overlap between platforms, so platform-reported numbers will add up to more than the store sees.

## About the data

The brand is anonymized. Budget and target are rounded, and average order value and gross margin are placeholders, so treat the outputs as illustrative.

## For developers

`python3 model/build.py` rebuilds `data/` and the charts in `docs/` from the assumptions file. `index.html` is the calculator: one file, no build step.

---

**Wendel de Freitas** · E-commerce Director and growth marketer in Miami. 10+ years scaling DTC brands across the US, Europe, the Middle East and LATAM. I design and direct work like this and build it with Claude.

[Portfolio](https://www.wendelfreitas.com) · [All case studies](https://www.wendelfreitas.com/cases) · [LinkedIn](https://www.linkedin.com/in/wendel-de-freitas/)
