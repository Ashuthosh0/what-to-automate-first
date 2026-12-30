# 3. Rank the automation candidates

With timings in hand, you can put the list in order. We do it in two passes. The first removes anything unsuitable, using pass-or-fail gates. The second compares the money on what is left.

## The trouble with one total

A common scoring sheet awards points for how often, how long, how risky and how hard, then adds them up. That lets a strength cancel a danger. Imagine the process that settles refund claims: its risk score is poor, but it runs constantly, so it can still come out on top. Certain weaknesses should never be cancelled out. We make those into gates.

## Four pass-or-fail gates

Two people should each give ratings from 1 to 5 without conferring.

**Are the rules clear?** Give 1 if the expert relies on instinct, 3 if rules are on paper but full of exceptions, and 5 if a newcomer could apply them. A rating of 2 or below fails.

**Is the data ready?** Give 1 for paper or memory, 3 for digital records in a mess, and 5 for structured records from a single source. A rating of 2 or below fails.

**Is it stable?** Give 1 if it is being changed at present, 3 if it shifts each year, and 5 if two years have passed without a change. A rating of 2 or below fails.

**How bad is a mistake?** Here a high number is bad. Give 1 for something trivial and simple to reverse, 3 for an annoyed customer, and 5 where money, health, legal matters or somebody's livelihood are affected. Only a 5 fails.

A gap of two or more between the raters calls for a conversation, not an average. The likely cause is that one of them has information the other lacks.

Failing a gate tells you what to do next. It does not end the matter.

| What failed | Do this |
|---|---|
| Rules | Put them in writing and try them against ten old cases |
| Data | Repair the source form or system |
| Stability | Hold off until the changes are complete |
| Consequences | Automate the groundwork and leave a human to decide |

## Use the script

```bash
python examples/rank_candidates.py                      # our samples
python examples/rank_candidates.py path/to/yours.csv    # your list
```

The [ranking script](../examples/rank_candidates.py) takes the [work list](../templates/work-list.csv), applies the gates, does the financial sums and states a conclusion for each line. The eight samples are all hypothetical.

| Work item | Hours freed | Monthly net | Year one, cautious | Payback, cautious | Conclusion |
|---|---|---|---|---|---|
| Route incoming enquiries | 22.5 | 961 | 3,864 | 4.9 months | Start here |
| Enter shop orders in billing | 51.0 | 1,175 | 3,480 | 6.8 months | Schedule it |
| Send clients a weekly update | 24.0 | 512 | -2,094 | 20.0 months | Schedule it |
| Book site visits | 22.4 | 583 | -1,081 | 15.5 months | Let the process settle |
| Sign off larger refunds | 5.0 | 145 | -3,114 | 70.8 months | A human decides |
| Site chatbot | 3.8 | -80 | -8,806 | Never | Repair the data |
| Read supplier bills | 14.7 | 398 | -3,880 | 34.0 months | Keep doing it by hand |
| Prepare the board pack | 3.0 | 15 | -4,776 | Never | Keep doing it by hand |

What does this tell us?

- **Hours alone do not decide it.** Order entry frees the most time. Its higher build price means the money returns slightly later. There is little between the top two, and you could sensibly begin with either.
- **Annoyance does not decide it either.** The board pack takes six unpleasant hours, but only monthly, so automation never recovers its cost. Make the pack shorter.
- **The chatbot runs at a loss.** Looking after it costs more than it saves with this few questions. At 2,000 a month the result might change.
- **Visit booking would return its cost slowly,** but its steps are in flux, so it has to wait.

"Start here" requires cautious payback in six months or less. Anything beyond 24 months is labelled "keep doing it by hand". We chose both thresholds ourselves, and you can edit them in the script to fit your company.

## Use judgement on top

A ranked list opens the discussion. Bring in the factors that the arithmetic cannot see:

- **What depends on what.** Several projects may be stuck until customer records are clean. Often the starting point is [a CRM and pipeline that people trust](https://hexpilotai.com/solutions/crm-pipeline-automation).
- **Quality of evidence.** Timed work should outrank anything labelled "Guess only". The script names its guesses at the end, so go and time them.
- **Practice.** Running an automation is a skill. With two similar candidates, the smaller one is the better teacher.
- **Goodwill.** Take away the job everyone detests and later changes will be easier.
- **The customer's wait.** Cutting it can be worth more than staff hours.

If you choose a different order from the script, note why. You will want that note at review time.

## Ask whether AI is needed

Go for the plainest tool that does the job:

- Data has to travel from one tool to another: connect them, with no AI involved.
- A fixed rule has to be applied: set it up in software you already have.
- Free text has to be sorted or mined for details: a language model, with checks on its output.
- The same questions keep coming: an [assistant that answers from approved material](https://hexpilotai.com/solutions/business-knowledge-assistant).
- Simple phone calls have to be taken: a voice agent that can pass the caller to a human.
- Judgement, negotiation or comfort is called for: a human.

Quick successes tend to come from the first two, which is the territory of [connecting tools through workflows](https://hexpilotai.com/solutions/workflow-automation). Such projects are cheaper to operate, and when they break you can see it more easily.

## Challenge your own list

- Did the figures come from the same person who is asking for the project?
- Has a supplier planted one of the ideas? That includes us.
- If volume dropped by 30%, would your three leaders still lead?
- Were you gentler when rating your own department?

When suppliers offer AI for customer contact, put the price of a human beside theirs. Our comparison of [AI with a staffed answering service](https://hexpilotai.com/blog/ai-vs-human-answering-service) demonstrates a fair way to do so.

Continue to [costs and payback](04-costs-and-payback.md).
