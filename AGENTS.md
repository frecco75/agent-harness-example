# Entry point for agents

## Before acting

1. Read [policies/action-policy.md](policies/action-policy.md) in full. It applies to every task and every role.
2. Look up [memory/README.md](memory/README.md) for what earlier sessions learned.
3. Open only the files the task needs.

## Roles

| Need | Role |
|---|---|
| Split a request and hand out the work | [coordinator](.claude/agents/coordinator.md) |
| Write code and its tests | [developer](.claude/agents/developer.md) |
| Review a change before it is merged | [reviewer](.claude/agents/reviewer.md) |

## Done means

Every check ran. End with one status: DONE, DONE_WITH_CONCERNS or BLOCKED, and say what was not verified.
