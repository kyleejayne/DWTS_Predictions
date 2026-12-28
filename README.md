# Predicting Dancing with the Stars Finalists

Which *Dancing with the Stars* (DWTS) contestants will reach the finale, judging only by what is known after Week 1? This project estimates each contestant's probability with logistic regression, then turns it into a back-or-pass betting decision.

**Authors:** Erika James, Mia Cardon, Kylee McMullin, Molly Staheli

## Key results

The final model is a LASSO logistic regression. On 82 held-out contestants:

| Metric | LASSO | Baseline (never bet) |
|---|---|---|
| Log loss | 0.452 | 0.593 |
| AUC | 0.828 | 0.500 |
| Accuracy at 0.40 cutoff | 79.3% | 72.0% |
| Average cost per contestant | $25.00 | $42.07 |

- **Week 1 score and age are the clearest signals.** Each extra judge point multiplies the odds of reaching the finale by about 1.90 (95% interval 1.49 to 2.60). Each extra decade of age multiplies them by about 0.58 (0.47 to 0.69).
- **Gender and prior dance experience are only suggestive.** Their intervals include 1.
- **Industry should not drive decisions.** Several groups are too small to estimate reliably.

## Decision rule

A bad bet is assumed to cost $100 and a missed finalist $150, so the break-even probability is 100 / (100 + 150) = 0.40. **Back a contestant only when the predicted probability is at least 0.40.** For a different stake or payout, recompute the cutoff as `C_FP / (C_FP + C_FN)`.

## Data

- **Source:** a Kaggle dataset covering seasons 1–32, extended by the team with 27 contestants from seasons 33 and 34
- **Excluded:** season 15 (All-Stars, returning celebrities) and season 35 (still airing during the project)
- **Sample:** 408 contestants, of whom 115 (28%) were finalists
- **Outcome:** `Finalist`, meaning the contestant competed in the season's
