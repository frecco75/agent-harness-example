# Agent harness example

A small, generic example of **harness engineering**: everything around a coding agent that makes its work predictable.
It is a starting point to read and copy, not a product.

| Piece | File | What it does |
|---|---|---|
| Entry point | [AGENTS.md](AGENTS.md) | Routes the agent to the few documents a task needs |
| Roles | [.claude/agents/](.claude/agents) | A coordinator, a developer and an independent reviewer, each with its own tools |
| Guardrails | [policies/action-policy.md](policies/action-policy.md) | What an agent does alone, asks first, or never does |
| Memory | [memory/README.md](memory/README.md) | Durable knowledge, one fact per entry, with its date and source |
| Evaluations | [evals/](evals) | Typical requests with what the answer must and must not say |
| Health check | [scripts/health.py](scripts/health.py) | Broken links and incomplete roles fail the CI |

## Ideas behind it

- **Index, not dump.** The agent loads the smallest set of documents that answers the request.
- **Least privilege.** The reviewer can read but cannot edit.
- **Test the harness like code.** A change to the instructions is checked by evaluations, not by impression.
- **Every mistake leaves something behind**: a test, an evaluation case or a memory entry.

## Run it

```bash
python3 scripts/health.py              # static checks, no model call
python3 -m unittest discover -s tests  # tests of the scripts
python3 scripts/evals.py               # asks Claude Code each case, read-only
```

Python 3.9 or later, no dependency. The evaluations need the `claude` command line and consume tokens.

## License

[MIT](LICENSE)
