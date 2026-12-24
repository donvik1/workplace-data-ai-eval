# Can AI be trusted with decisions about people's work?

Six statistics and data problems for testing AI models, with checked answers, scoring rubrics and an automatic verifier. Employers use data to decide who gets hired, who can work from home and which managers get investigated. A believable wrong number can treat someone unfairly.

All the data is made up by `build_data.py`. It describes no real people or employers.

**Status:** in progress. The problems, answers, rubrics and verifier are ready. No AI models have been tested yet.

## The problems

Each one has a mistake that is easy to make and gives a believable wrong answer.

| # | Question | What it tests |
|---|---|---|
| 1 | How many hours did each department work? | Joining tables without counting an assignment twice |
| 2 | How many applicants get a reply within 7 days? | Handling people who are still waiting |
| 3 | Does a new job advert work? | Reading a trial result that isn't conclusive |
| 4 | Do remote teams deliver? | Comparing teams with different work (Simpson's paradox) |
| 5 | Is one office driving people away? | Testing many things at once |
| 6 | How big should the next trial be? | Working out a sample size, checked by a verifier |

## Results

**No real results yet.** The scores below are simulated, to show how results will be reported. They don't describe any real AI model.

| Problem | Example Model A (simulated) | Example Model B (simulated) |
|---|---|---|
| 1. Hours worked | 2/10 | 9/10 |
| 2. Reply times | 10/10 | 1/10 |
| 3. New job advert | 9/10 | 8/10 |
| 4. Remote or office | 8/10 | 10/10 |
| 5. Staff leaving | 4/10 | 9/10 |
| 6. Sample size | 9/10 | 4/10 |
| Total | 42/60 | 41/60 |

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
- `responses/`: where the models' unedited answers will go
- `grades.csv`: where every score will go, with a reason

## How it was made

The data, problems, reference answers, rubrics and verifier were drafted with Claude Code.

## Limits

Six problems, one answer per model and one grader. Results will show how the tested models handled these questions, not which model is better overall.
