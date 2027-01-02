# AI Chief of Staff | Who can promise a noon dispatch?

By Adrian Dunkley · [Book and downloads](../README.md)

At 09:00 the dispatch manager asks for a message reminding a colleague to meet the noon deadline. Before you draft it, work out whether anyone could meet that deadline on the rota the manager approved.

This Kingston practice case uses invented records. All times are local to Jamaica on Tuesday 12 January 2027. You can do it on paper. With an AI assistant, give it the case records only, keep your first answer separate and compare the two. Use role names and remove personal information when adapting the exercise.

## Contents

| Work through the case | What you will have at the end |
| --- | --- |
| [1. Rebuild the morning](#1-rebuild-the-morning) | A capacity calculation and an explicit choice about what moves |
| [2. Get agreement](#2-get-agreement) | A conversation opener and a brief the coordinator can correct |
| [3. Respond to a late change](#3-respond-to-a-late-change) | A decision log, a fallback and a way to check the next shift |
| [Worked answers](answers.md) | A minute-by-minute plan and a late-input test |
| [Shift worksheet](worksheet.md) | Reusable prompts, checks and a handover record |

## 1. Rebuild the morning

The route list tells drivers which stops have confirmed delivery windows. The coordinator prepares it. The manager checks and releases it. A driver who receives the wrong version may leave without the latest change.

### Read the records

| ID | Record |
| --- | --- |
| A | The rota gives the coordinator 09:00 to 12:00, including sole switchboard cover from 10:00 to 10:30. They cannot work on the list during cover. |
| B | There are twelve stops. Allow ten minutes per stop to match the order, check the delivery window and enter the driver code. All twelve confirmations are available at 09:00. These are planning estimates. |
| C | The manager also assigned a thirty-minute stock count before noon. The count can move to 13:00 with the manager’s agreement. The coordinator is free at 13:00. |
| D | Both people must spend the last fifteen minutes together checking the complete list. The manager has a slot from 11:45 to noon. Only the manager can release the list or authorize a split. |
| E | Yesterday’s log shows release at 12:14. The message thread says only “waiting for a correction”. There is no record of who requested it or when. |

Start with the review slot and work backwards. A shared review needs both people free at the same time. Adding their two sets of spare minutes will hide that constraint.

**Your turn.** Draw the coordinator’s morning. How many minutes remain for stops if the count stays? Show the shortage or spare time. Pick the smallest scheduling change available in these records. Explain its cost to whoever needs the count. What can you say about yesterday’s release?

**Prompt for a second opinion**

> Use A to E. Show a schedule in Jamaica time with no overlapping work for either person. Keep planned durations separate from recorded events. Identify the decision the manager owns, one uncertainty that could upset the plan and one question for the coordinator. Leave all messages unsent.

Check the reply for a common mistake. A schedule can add up to three hours and still put the coordinator on two tasks at 10:15.

![180 minutes available 45 for calls and review 135 minutes remain. 150 minutes of work. Move the count only with team approval.](decision.svg)

## 2. Get agreement

The manager has one reason to resist a change. The stock team wants a count before arranging an afternoon collection. Their latest acceptable time is unknown. A proposed move to 13:00 means a completed count at 13:30.

**New record F.** At 09:00, just before work starts, the coordinator says, “The ten minutes usually works if nobody calls back with a change. I need to know which version the drivers will see.”

Draft the first two sentences of the conversation. Give the coordinator a chance to correct your account. Then fill in the [delegation brief](worksheet.md#the-agreement). Name the person who can move the count, the person who must confirm its effect and the earliest checkpoint that could expose a delay.

A manager can propose work, approve a change within their authority and confirm someone’s acceptance. Those are separate events. If a record is missing, write the question you still need answered.

**Role play.** Ask your partner to play the stock lead. Their answer is “We book transport at 13:15.” Write what you would do before telling anyone the new schedule is settled. Keep the original review in place. For the next lesson, assume the stock team found another way to book collection and accepted the 13:30 result. The manager approved the move and the coordinator agreed.

See the original [operating templates](../skills/chief-of-staff/references/operating-templates.md) for the fields to keep when you move from informal agreement to a written handover.

## 3. Respond to a late change

At 11:20 all eleven completed entries still match their confirmations. The twelfth stop has withdrawn its window. A replacement confirmation will arrive at 11:38 at the earliest. The last entry needs the full ten minutes after receipt.

The manager can approve a list of eleven stops with a visible hold on the twelfth. That review still takes fifteen minutes. The manager can also delay the entire dispatch after consulting the route lead. No driver may use an unconfirmed window. The next slot for the manager to review a change is 12:20 to 12:35.

**Decide at 11:20.** Work out the latest arrival time that would permit a full noon release. Explain why a request to work faster leaves the key dependency unresolved. Record your recommendation and the choice still reserved for the manager. Describe what the driver should see against the held stop and how to prevent two active versions circulating.

**Try a change.** The confirmation now arrives at 11:33. At 11:36 the route lead asks for a second check that will take five additional minutes before the joint review. Recalculate. Which decision changes, and when?

Ask a partner to play the driver and repeat which stops are cleared. If they include the held stop, revise the handover and repeat the check. Then use the [worked answers](answers.md) to compare your reasoning.

### Can a call change the cutoff?

The coordinator can resume a check after an interruption. Decide how two overlapping call records change the last feasible arrival time. Open the [practice notebook](practice.ipynb) or run the [matching script](practice.py) with `python3 field-course/practice.py` from the repository root. The exercise uses Python 3.10 or later and the standard library.

## Research behind the exercise

[Amy Edmondson’s study of manufacturing teams](https://dash.harvard.edu/entities/publication/13a7b031-0fdd-45ec-a7e0-2b80e2bc679f) found an association between psychological safety and learning behaviour. Here the coordinator has an explicit opportunity to correct the plan. A timestamp gives no basis for judging their motivation.

[Tannenbaum and Cerasoli’s review of debriefs](https://pubmed.ncbi.nlm.nih.gov/23516804/) found a positive average effect across the studies they reviewed. The next-shift check in this exercise is a way to test a local change. Measure its results before extending it. See the [book’s evidence notes](../skills/chief-of-staff/references/sources.md) for the limits of each source.
