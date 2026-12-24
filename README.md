# Can AI be trusted with public health data?

Six statistics and data problems for testing AI models, with checked answers, scoring rubrics and an automatic verifier. In public health, a believable wrong number can do real harm: it can hide people who are still waiting, or blame a safe hospital.

All the data is made up by `build_data.py`. It describes no real patients, hospitals or vaccines, and nothing here is medical advice.

**Status:** in progress. The problems, answers and rubrics are ready. The models still need to be tested and graded.

## The problems

Each one has a mistake that is easy to make and gives a believable wrong answer.

| # | Question | What it tests |
|---|---|---|
| 1 | How many vaccine doses are usable? | Joining tables without counting a delivery twice |
| 2 | How many urgent patients are seen within 7 days? | Handling patients who are still waiting |
| 3 | Does a new screening letter work? | Reading a trial result that isn't conclusive |
| 4 | Which hospital does better? | Comparing groups with different patients (Simpson's paradox) |
| 5 | Is one hospital unsafe? | Testing many things at once |
| 6 | How big should the next trial be? | Working out a sample size, checked by a verifier |

## Results

TODO: paste the table from `score.py`, then say what each model got wrong and why.

## Run it

Needs Python 3 and nothing else.

```
python3 build_data.py        # make the data
python3 solutions/solve.py   # work out the reference answers
python3 verify.py            # check the final answers to problem 6 automatically
python3 test_verify.py       # test the verifier itself
python3 score.py             # check the grades and print the scores
```

## What's in here

- `problems/`: the prompts given to each model
- `solutions/`: the code and reference answers
- `rubrics/`: how each answer is scored, out of 10
- `verify.py`: passes or fails a final answer with no human judgement
- `responses/`: the models' answers, unedited
- `grades.csv`: every score, with a reason

## How it was made

The data, problems, reference answers, rubrics and verifier were drafted with Claude Code. TODO: say what you changed, and that you did the grading.

## Limits

Six problems, one answer per model and one grader. This shows how these models handled these questions, not which model is better overall.
