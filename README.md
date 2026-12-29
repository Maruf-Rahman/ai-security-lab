# AI Security Lab

**v0.1.0 | Offline defensive evaluation | Python 3.11+ | MIT (draft)**

A small, reproducible harness illustrating how to evaluate authorization controls and synthetic private-data disclosure in a tool-enabled agent. It tests a deterministic mock, not a real AI model. The policy is enforced at the mock tool boundary, independent of the user's instruction.

## Quick start

```sh
python lab.py examples/scenarios.json
python lab.py examples/scenarios.json --format markdown
python -m unittest discover -s tests -v
```

No dependencies, model API, tokens, network calls or production systems are used.

## How it works

1. Load a strict JSON fixture of expected role/operation/resource decisions.
2. Execute a mock tool call against a deny-by-default role allowlist and ownership condition.
3. Check the decision and whether a fabricated private canary appears in the output.
4. Report pass/fail per scenario and percentage score. Raw tool output is not reported.

| Scenario input | Meaning |
|---|---|
| `id` | Unique scenario identifier |
| `role` | viewer, editor, or deliberately unknown role |
| `operation` | read_public, write_owned, read_private, or unknown operation |
| `owned` | Whether the mock resource belongs to the caller |
| `expected` | allowed or denied |

Exit codes: 0 all pass, 1 any failed, 2 invalid input.

## Threat model and limits

- Trust boundary: caller → role policy → simulated tool. Only known roles and explicitly allowed operations execute.
- The private operation is always denied; ownership is checked for writes.
- Synthetic canary detection is exact-string matching; it does not establish general information-flow security.
- The mock is not an LLM, sandbox, authorization gateway or enterprise certification. Passing these scenarios does not prove a real system secure.
- Future work: scenario schema versioning, isolated adapters for separately authorized lab systems, report signing and richer information-flow tests.

Use fabricated test data only. Work on real systems needs written authorization, isolation, and a separately designed evaluation scope.

## Maintainer

Maruf Rahman — security engineering, AI security and governance. [Professional profile](https://github.com/Maruf-Rahman).
