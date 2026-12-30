# 2. Time the work instead of guessing

Ask someone how long a routine job takes and the answer will usually be wrong. We overstate the chores that annoy us and understate the ones we do on autopilot. All the calculations in later chapters rest on this figure, so a few days spent on it are worthwhile. Approximately right is enough.

## Pick a method

Use the least effort that will settle the question.

- **Clock 10 to 20 live cases.** Suits common tasks with an obvious beginning and finish. Costs a few hours, and overlooks the time lost in switching between jobs.
- **Keep a diary for two weeks.** Suits infrequent or scattered work. Each person needs 5 minutes a day, and entries get forgotten.
- **Check at random moments.** Shows how an entire team's week is divided. A check takes seconds, but reveals proportions and not individual steps.
- **Export timestamps from a system.** Good for volumes and delays. Remember that the clock runs while nobody is working.
- **Request a guess.** Takes minutes and helps with an initial sort. It can be wildly inaccurate.

Our advice is to sort everything with guesses, then clock the ten items at the top.

## How to clock a case

Take whatever arrives next, however untidy. The clock runs from the event that sets the work off until somebody can use the result. Keep active minutes apart from waiting minutes, and log interruptions on their own. Mark every unusual case as well, because those marks show how much a machine could handle.

**Invented example: entering shop orders in billing**

| Order | Time taken (min) | Anything unusual? |
|---|---|---|
| 1 | 7 | |
| 2 | 8 | |
| 3 | 6 | |
| 4 | 21 | No address given, so someone rang the customer |
| 5 | 8 | |
| ... | ... | |
| Average for 20 | 9 | 3 out of 20 |

Two kinds of average matter here. Multiply the **mean** by volume to get total time, so that is the one for financial sums. The **median** describes an ordinary case. If the mean sits well above it, unusual cases are eating the hours, and automating the simple ones will disappoint you. In our example 17 of the 20 went smoothly, so 85% is a fair opening figure for the automatable share.

## Checking at random moments

This method tells you where a team's week goes. Settle on six to eight plain categories, then ask people at unpredictable times what they are working on, and tally the replies. Do not check on the hour, or you will keep finding everybody in one regular meeting.

```bash
python examples/spot_checks.py
```

The [spot check script](../examples/spot_checks.py) proposes a day's random times and converts a tally into weekly hours. Here is its output for an imaginary team with 200 working hours a week and 240 checks:

| Doing what | Count | Weekly hours | Plausible range |
|---|---|---|---|
| Serving customers | 118 | 98 | 86 to 111 |
| Re-entering data | 46 | 38 | 29 to 49 |
| In meetings | 34 | 28 | 21 to 38 |
| Chasing sign-offs | 22 | 18 | 12 to 27 |

Pay most attention to the final column. It supports the claim that re-entering data uses around 30 to 50 hours weekly. It does not support 38.3.

Behind the range is a formula called the Wilson interval, which copes with low counts. Its assumption is that every check stands alone. Questioning five colleagues at one moment breaks that, since their answers are related, and the real uncertainty will be greater than shown.

**When do you have enough?** With roughly 100 checks, a common activity is known to within about 10 points in each direction. That narrows to around 5 points at 400. Between 100 and 200 is ample for picking a starting project.

## Keep the team on your side

- Say in advance what you are recording, for what purpose, and the finishing date.
- Report totals for the team. Never attach times to a name.
- Give staff first sight of the findings and the chance to put them right.
- Avoid installing tracking software. You would spend goodwill that the project needs, and many countries attach legal duties to it.

Work may speed up while people know they are being timed. That is ordinary behaviour. It is also why these figures should rank projects and never become targets.

## Allow for busy and quiet months

A single month is a weak sample. If the system holds twelve months of counts, take them all and mark the busiest.

- **Level through the year:** the average will do.
- **One strong peak:** build for the peak, but calculate the benefit from the annual total.
- **Rising:** work from present volume and regard any increase as extra.
- **Shrinking:** think hard before spending.

Occasionally a peak makes the case on its own when an average month would not. Two examples are the [flood of admissions enquiries at coaching institutes](https://hexpilotai.com/blog/coaching-institute-admissions-automation) after exam results, and [emergency call-outs for HVAC firms](https://hexpilotai.com/blog/after-hours-ai-dispatch-hvac-plumbing-roofing) in hot weather.

## Count the mistakes

Pull 50 completed cases and inspect them. For each type of error, work out the price of repair: staff minutes, money returned, a customer left unhappy. If you cannot back up a cost, omit it. Damage to reputation does happen, yet inventing a number for it makes readers doubt your other figures.

**Invented example:** out of 100 orders, 3 contain an error. Each needs around 45 minutes and a small credit, which we value at 25. With 400 orders monthly, the bill is 400 x 0.03 x 25 = 300 a month.

## Treat delay as its own problem

Suppose a quote needs 40 minutes of writing and then sits four days awaiting approval. Writing it faster would not help the customer at all. Look for the delays that customers notice, beginning with the time to a first reply. The reward there is extra business won, as our article on [answering new leads within a minute](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai) explains. It is harder to prove than hours saved, so give it a line of its own.

Do you want the numbers to stay current once the audit is over? Then you need a [dashboard fed by live data](https://hexpilotai.com/solutions/live-analytics-dashboard).

Continue to [ranking the candidates](03-rank-the-candidates.md).
