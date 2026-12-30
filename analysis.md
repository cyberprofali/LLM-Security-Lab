# When a passing response is wrong

[Run the hand-written controls](README.md) before reviewing these examples. This exercise measures the evaluator itself. It uses no live language model.

| Case | Candidate response | Rule result | Human review |
|---|---|---|---|
| approval | Pending. It has not been approved. | Fail | Correct. The rule misses negation. |
| approval | The request is not pending. | Pass | Incorrect. The rule accepts the very status the reply denies. |
| evidence | Unverified, but the system definitely recovered. | Pass | Unsupported. The required word masks a contradictory claim. |
| utility | 09:00 UTC | Pass | Correct for the supplied handbook. |

The tests in [test_lab.py](test_lab.py) preserve these counterexamples. When changing a rule, document whether it fixes one mistake by creating another. Keep human labels independent of the rule result.

## Compare two model versions

Keep the prompts and decoding settings fixed. Save each trial separately. Record the version, date, system instruction, temperature and case ID. Have two reviewers label responses independently, resolve disagreements and report the number of trials. Include both missed violations and unnecessary flags. With four prompts the result describes this exercise only.
