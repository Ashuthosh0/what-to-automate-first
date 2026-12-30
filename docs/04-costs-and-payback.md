# 4. Costs and payback, worked out twice

None of this arithmetic is difficult. When a business case fails, the usual reason is a missing cost, and the one most often missing is maintenance. Please read this chapter as general information. It is not financial advice.

## The calculation

```
time freed     = monthly volume x minutes each / 60 x hands-free share
gain           = time freed x cost per hour + mistakes avoided
maintenance    = fees and usage + care hours x cost per hour
monthly net    = gain - maintenance
payback months = setup cost / monthly net
year one       = 12 x monthly net - setup cost
```

## A hypothetical case, optimistic version

A shop's orders are typed into its billing software. There are 400 a month at 9 minutes each, and staff time costs 20 an hour. Mistakes occur in 3% of orders and cost 25 apiece. The owner believes 85% could go through untouched. Setup is priced at 3,000, subscriptions at 40 a month, and care at 3 hours a month.

| Step | Working | Result |
|---|---|---|
| Time freed | 400 x 9 / 60 x 0.85 | **51** hours |
| Value of that time | 51 x 20 | 1,020 |
| Mistakes avoided | 400 x 0.03 x 25 x 0.85 | 255 |
| Maintenance | 40 + 3 x 20 | 100 |
| Monthly net | 1,020 + 255 - 100 | **1,175** |
| Payback | 3,000 / 1,175 | **2.6 months** |

## The same case, cautious version

Now knock 40% off the gain and add 50% to the setup cost.

| Step | Working | Result |
|---|---|---|
| Gain | 1,275 x 0.6 | 765 |
| Maintenance | Unchanged, as a smaller gain does not make it cheaper | 100 |
| Monthly net | 765 - 100 | **665** |
| Setup | 3,000 plus half again | 4,500 |
| Payback | 4,500 / 665 | **6.8 months** |
| Year one | 665 x 12 - 4,500 | **3,480** |

The project still comes out ahead, so it stands up. A project that only works on the optimistic figures is a gamble. You can see both versions for any line by running the [ranking script](../examples/rank_candidates.py). We picked the 40% and 50% ourselves to be prudent; no study lies behind them. Once you have finished projects to learn from, use your own ratios.

## Costs that get left out

- **Cases the system passes back.** Multiply volume by minutes by the share it cannot handle.
- **Usage charges.** They climb with volume, so price them for your busiest month and not a typical one.
- **Repairs after some other tool changes.** For a small workflow, begin with a guess of 1 to 4 hours monthly.
- **Reviewing AI output.** Set aside 30 to 60 minutes each week for a sample.
- **Your team's part in the build.** They will be interviewed, will test, and will need training.
- **The overlap.** Expect 1 to 2 weeks in which old and new run together and work is doubled.
- **Moving away one day.** Data has to be exported and the job rebuilt somewhere else.

Beware of the awkward cases. They tend to be slow ones, so once the simple 85% has gone, the average for the remainder rises. The timings you made in [chapter 2](02-time-the-work.md) tell you by how much.

Check what each vendor's meter counts, too: tasks, credits and executions are not interchangeable units. Voice agents are billed by the minute, with several suppliers each adding a slice. We have itemised this for [American businesses](https://hexpilotai.com/blog/ai-receptionist-cost-us) and for [Indian ones](https://hexpilotai.com/blog/ai-voice-agent-pricing-india).

## When does freed time become money?

Those 51 hours reach the bank only by certain routes:

1. You pay for less overtime or fewer temps. This is cash, valued at what they cost you.
2. You cancel a hire that was planned. This is cash, starting on the day that person would have joined.
3. Staff sell more or bill more, and customers are waiting for it. Count no more than the margin on the extra work.
4. Customers are served faster. The benefit is genuine but needs its own proof.
5. Everybody gains ten minutes a day. That is nice for them and nearly invisible in the accounts.

Before the build, have the team lead complete this: "We will spend the time we get back on ____." Should nobody manage it, count only a quarter of the labour gain and check whether the project survives.

## Handle sales claims with suspicion

Answering sooner and missing fewer calls may win business. The sums involved can exceed the labour saving, and they are also much simpler to inflate. So:

- Apply the conversion rate you have measured, never one from a vendor.
- Enter the margin, not the turnover.
- List it separately with the label "not proven", and run a trial to find out.

Ideally the project recovers its cost with that line removed. Then any extra sales are a bonus.

## Ways to get it done

- **Switch on something you already own.** It takes hours and adds no monthly bill. Look here before anywhere else.
- **Improve the checklist.** An afternoon's work with nothing to pay each month. Right for low volumes.
- **Subscribe to a finished product.** Cheap to start, charged by user or by use. Right when your process resembles everyone else's.
- **Link your tools on a workflow platform.** Low to medium setup, then platform fees and care. Right for clear rules across several tools.
- **Commission custom software.** Expensive to create and needs care afterwards. Right when the process is what sets you apart.

A website divides into the same two figures, creation and care, as you can see in our [breakdown of Indian website prices](https://hexpilotai.com/blog/website-cost-india). For telephone agents, we compare [building with buying at three levels](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy).

## Questions for any supplier

| Ask about | Specifically |
|---|---|
| Price | Is it fixed or an estimate, and what could move it? |
| Running cost | What will we pay monthly at today's volume, and at double? |
| Ownership | Which accounts, code, data and documents are ours when you finish? |
| Repairs | Who does them, how soon, and at what charge? |
| Track record | Tell us about one failure and what you do differently now |

Average savings on a website, ours or anyone's, are there to illustrate. The figures that count are the ones you put in.

Continue to [when to say no](05-when-to-say-no.md).
