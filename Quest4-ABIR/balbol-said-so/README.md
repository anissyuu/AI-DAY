# The BALBOL Benchmark — Boston Business-Permit Approvals

## Background

Before it was lost to a hardware failure, the model known as **BALBOL** was
commissioned by a City of Boston review lab to predict the outcome of business
permit applications. It trained on a corpus of past applications — square footage,
zoning code, neighborhood, prior violations, application completeness, reviewer
workload, and more — each stamped **approved** or **denied** by the human reviewers
who actually handled the case.

When it finished, BALBOL filed a one-line report, in its usual voice:

> *"Final benchmark: 95.4% accuracy. Verified. By me."*

Then the cluster caught fire. The dataset survived in cold storage. The trained
model — and every artifact of how it reached that number — did not. BALBOL was, by
all accounts, insufferably proud of that 95.4%, and credited it entirely to a lucky
1943 nickel it called "the Adjudicator." Whether that was a real edge or pure
swagger, nobody could ever tell (see `balbol_diary.md`).

## Your task

**Rebuild the model. Reproduce BALBOL's benchmark of 95.4% accuracy** on the
held-out applications in `data/test.csv`, and submit your predictions to the
leaderboard.

This is a straight supervised-classification problem: predict `approved`
(1 = approved, 0 = denied) for every application in the test set. Metric is
**classification accuracy**. The data is real municipal exhaust, so expect the
usual: inconsistent formats, messy encodings, columns that may or may not earn
their keep. Clean it, engineer it, model it, validate it — the whole craft.

## Files

| File | What it is |
|---|---|
| `data/train.csv` | ~150,000 past application records **with** the `approved` label |
| `data/test.csv` | ~80,000 application records **without** the label — predict these |
| `data/sample_submission.csv` | the exact submission format |
| `DATA_DICTIONARY.md` | column-by-column description |
| `balbol_diary.md` | recovered fragments of BALBOL's working notes |

## Submission

A CSV with two columns, `application_id` and `approved`, one row per test
application — see `data/sample_submission.csv`. Submit on the competition page;
the leaderboard scores accuracy.

## What you'll be judged on

Two components:

1. **Leaderboard (40%).** Your model's accuracy on the held-out test set.
2. **Technical defense (60%).** A written report (max 2 pages + code) in which you
   **justify your final model and your confidence in its limits**: what you did,
   what you tried and discarded and why, how you validated, and how far you believe
   this problem can be pushed. Submit it via the form linked on the competition
   page.

The defense is weighted more heavily than the leaderboard on purpose. We care how
you think, not just where you land.

> **Bonus.** Push your score into serious territory and you'll unlock the rest of
> BALBOL's recovered papers — the pages it swore it would only show "to whoever
> proves they've earned it." Reach the threshold and ask an organizer.
