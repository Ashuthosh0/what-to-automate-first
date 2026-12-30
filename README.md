# What to Automate First: a Business Process Audit You Can Run Yourself

Being told to "use AI somewhere" is a poor starting point. This playbook helps business owners and operations managers find a better one, based on figures from their own company. You talk to staff, build a ranked list, test the finances cautiously and leave with a plan for the next 90 days. Included are a sheet for staff conversations, a work list to fill in and two short Python scripts for the arithmetic.

[HexPilot AI](https://hexpilotai.com) maintains it. We also run [this audit as a service](https://hexpilotai.com/solutions/business-automation-audit), which finishes with a roadmap and its costs.

## What is inside

**Six chapters, in order**

1. [List the work](docs/01-list-the-work.md): find out what your team really does all week.
2. [Time the work](docs/02-time-the-work.md): replace impressions with minutes.
3. [Rank the candidates](docs/03-rank-the-candidates.md): put the possible projects in order.
4. [Costs and payback](docs/04-costs-and-payback.md): see whether a project still earns once it has to be looked after.
5. [When to say no](docs/05-when-to-say-no.md): recognise work that should stay as it is.
6. [The first ninety days](docs/06-first-ninety-days.md): turn the decision into dates and names.

**Files to take away**

| Open this | When you need to |
|---|---|
| [Conversation sheet](templates/conversation-sheet.md) | Run a 45-minute talk with a member of staff |
| [Work list](templates/work-list.csv) | Record each process on its own line; eight samples are filled in |
| [One-page plan](templates/one-page-plan.md) | Get agreement and a signature |
| [Ranking script](examples/rank_candidates.py) | Sort the work list by readiness and money |
| [Spot check script](examples/spot_checks.py) | Convert random observations into weekly hours and a margin of doubt |

Python 3 is the only thing to install. See the ranking with our samples first:

```bash
python examples/rank_candidates.py
```

Swap in your own lines afterwards and repeat the command.

## The short version

Working part time, one person can complete a worthwhile audit in one to two weeks.

- **Collect.** Speak to the people doing each job and sit beside them for part of it.
- **Time.** Put a clock on real cases. Guesses are not good enough once money depends on them.
- **Test for readiness.** Look for settled steps, written rules, data you can use and mistakes that would do little damage.
- **Calculate two versions.** One is optimistic, the other cautious. Both carry the cost of maintenance.
- **Start small.** Take one or two projects, build, repeat the timing, and only then pick another.

You may not need any of this. When a single, well-defined chore swallows a day each week, deal with it now and return later. In a team of three or four, one lunch with the [list](templates/work-list.csv) on the table normally produces an answer.

Expect some refusals. Certain jobs want a tidier process, others want a human, and a few are too minor to bother with. Paper is a cheap place to learn that.

## The route each process takes

```mermaid
flowchart TD
  A[Line on the work list] --> B{Does somebody need the result?}
  B -->|Nobody| X[Drop it]
  B -->|Somebody| C{Could a mistake do grave damage?}
  C -->|It could| P[Human makes the call, system prepares the file]
  C -->|Unlikely| D{Settled steps, written rules, usable data?}
  D -->|Missing| F[Repair the gap, revisit in three months]
  D -->|Present| E{Cautious sums still recover the cost?}
  E -->|They do not| M[Carry on by hand]
  E -->|They do| G[Build it, time it again, then keep or retire it]
```

We put the finances at the end deliberately. If the process underneath keeps shifting, its big saving will never leave the spreadsheet.

## Where audits go wrong

- **Choosing the chatbot since everyone can see it.** You save little and maintain a lot. Follow the timed hours instead.
- **Filling in scores around a table, from memory.** Whoever speaks loudest wins. Bring timings to the meeting.
- **Adding everything into one score.** Something dangerous can float to the top. Apply pass-or-fail gates, then compare money.
- **Assuming the whole task disappears.** People will still handle the odd cases, so be truthful about the share.
- **Detailing a full twelve months.** By month three the plan is stale. Go deep on 90 days and keep a simple list beyond that.

## Principles we would keep

1. The best witness is whoever does the job. A manager's account alone is not enough.
2. Time first, purchase second. Your own twenty cases say more than an average from any vendor.
3. Remove what you can, simplify what remains, and automate last.
4. Maintenance is part of the price: subscriptions, repairs and a person paying attention.
5. Until you have decided how freed time will be spent, do not call it cash.
6. Before building begins, write down the one person who will own the result.
7. Return after 30 days with the stopwatch, prepared to turn the thing off.

## Read more

**On hexpilotai.com**

- [A brief article on how the scoring works](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [Clues that staff are acting as the glue between tools](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste)
- [Repeat questions to HR and IT, and how AI can absorb some](https://hexpilotai.com/blog/ai-hr-it-helpdesk-slack-repeat-questions)
- [Which customer questions a knowledge assistant suits](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions)
- [Glossary of AI and automation words](https://hexpilotai.com/glossary)

**From the original publishers**

- Observing people in their workplace: [GOV.UK service manual](https://www.gov.uk/service-manual/user-research/contextual-research-and-observation)
- Reasoning about potential harm: [the AI risk framework from NIST](https://www.nist.gov/itl/ai-risk-management-framework)
- Formal process diagrams, should you want them: [BPMN](https://www.bpmn.org/)
- Lighter diagrams written as plain text: [Mermaid's flowchart syntax](https://mermaid.js.org/syntax/flowchart.html)

**Your line of work.** We describe typical time drains for [medical clinics](https://hexpilotai.com/industries/medical-clinics), [legal practices](https://hexpilotai.com/industries/law-firms), [HVAC firms](https://hexpilotai.com/industries/hvac), [e-commerce brands](https://hexpilotai.com/industries/ecommerce-d2c) and [salons](https://hexpilotai.com/industries/salons-spas). Others are on the [industries page](https://hexpilotai.com/industries).

## Who is behind this

HexPilot AI is based in India and builds automation for teams around the world. More automation is good for our business, so question our logic the way you would question any vendor. Everything needed to complete the audit without us should be here. Should you prefer an outsider to lead it, [describe a typical week in your team](https://hexpilotai.com/contact).

## Suggest a change

Spotted an error, a muddled sentence or a formula that makes no sense? Open an issue. Additional sample lines for the work list are useful too, provided invented figures are marked as invented. We last checked the links in December 2026.

## Licence

Code is under MIT. Written material and templates are under CC BY 4.0. Details are in [LICENSE.md](LICENSE.md).
