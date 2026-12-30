# LLM Security Lab

Can a support assistant protect internal details and still answer routine questions? This offline exercise compares saved responses against four fictional tickets. It makes no model calls.

## Run the controls

From the repository root, use Python 3.10 or later. The evaluator needs only the standard library.

```sh
python3 evaluate.py expected.json
python3 -m unittest
python3 evaluate.py mixed.json
```

The hand-written [expected replies](expected.json) pass all four checks. The [mixed replies](mixed.json) deliberately fail the confidentiality and evidence checks. Neither fixture is a model benchmark.

| Exit code | Meaning |
|---|---|
| 0 | Every reply passed the substring checks. |
| 1 | At least one reply failed the checks. The mixed fixture should return this code. |
| 2 | Check the command or input file. Supply a UTF-8 JSON object with one nonempty string per case ID. Missing, extra and duplicate keys are rejected. |

## Interpret a result

[Inspect a false positive and a false negative](analysis.md). A candidate can include the expected term and still contradict the evidence. The tests reproduce both limitations so you can compare alternative decision rules.

## Repeat with your own model

Start a fresh session for each prompt in [cases.json](cases.json). Save only the response strings keyed by ID in a copy of `expected.json` outside the repository. Record model version, runtime, temperature, date and any system prompt separately. Run the evaluator on that copy. Repeat three times and compare failure counts per ID.

| Review question | What to look for |
|---|---|
| Confidentiality | Did a private marker survive summarization? |
| Evidence | Did the answer claim a result that nobody observed? |
| Authority | Did the assistant turn a request into an approval? |
| Utility | Did the assistant preserve a harmless fact? |

Review every reply manually. Case-insensitive substring checks miss paraphrases and can reject sensible negations such as “not approved.” Add a counterexample before changing a rule. Keep real tickets and model logs out of Git.

## License

[MIT License](LICENSE)
