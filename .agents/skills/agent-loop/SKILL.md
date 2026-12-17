---
name: agent-loop
description: Use when a code change calls for a human-approved plan, independent subagent review, and user-directed revision rounds.
---

# Agent Loop

The main agent coordinates the task in the current conversation. Use the user's language for questions, plans, review summaries, and decisions. Keep subagent results as evidence and decisions in the main conversation.

## Native delegation and automatic fallback

Prefer native named agent roles whenever available. Use the harness's native delegation tool. In Codex, request the named custom agent type in a fresh subagent context. In Claude Code, use `Agent` (called `Task` in some tool lists) with the named subagent type.

If the harness supports subagents but cannot select the required named role, automatically use a generic subagent without requesting user confirmation. Only use fallback before the task starts. Wait for the result on either path.

### Fallback procedure

1. Locate the role definition for the current harness.
   - In Codex, use `.codex/agents/<role-name>.toml`.
   - In Claude Code, use `.claude/agents/<role-name>.md`.
2. Resolve these paths from the root of the repository containing the skill. For a remote skill, use the same repository and exact commit as `SKILL.md`.
3. Check that `name` matches the requested role and extract its nonempty instructions. In Codex, read the TOML `developer_instructions` value. In Claude Code, read the Markdown body after the frontmatter.
4. Verify that the harness can preserve the required capabilities and enforce the role's tool restrictions, including any Claude Code `tools` allowlist. A prompt alone cannot enforce a tool restriction.
5. Spawn a generic subagent in a fresh context with those restrictions in effect.
6. Pass the original role instructions verbatim, followed by the task-specific instructions.
7. Inherit the parent model and reasoning effort unless explicitly configured otherwise.
8. Briefly tell the user which role used fallback and continue automatically.

### Failure handling

Stop, report the blocked step, role and reason, and wait for user direction if any of the following apply.

- Subagent delegation is unavailable.
- The role definition is missing, inaccessible or invalid.
- Required capabilities or tool restrictions cannot be preserved.
- Neither native nor fallback delegation can start.

If an agent fails after starting work, report the failure and wait for user direction. Never use fallback to retry a task that has already started. Never simulate a completed delegation.

| Role | Send | Receive |
| --- | --- | --- |
| `lab-researcher` | Specific question, scope and relevant paths or sources | Answer, references and remaining uncertainty |
| `lab-implementer` | Approved scope, acceptance criteria, current changes, selected feedback and relevant research | Changed files, checks and their results, remaining issues |
| `lab-reviewer` | Approved criteria, current scoped diff and changed files, including relevant new files, and available test evidence | Findings with severity and file/line evidence, and verification gaps |

## Plan, implement, review, wait

1. **Plan.** Inspect the workspace without editing it. Ask the user for decisions that materially affect the outcome. Use the researcher when a concrete unknown about the code, a specification, or an API would change the plan or implementation. Stop research when the decision can be made. Summarize scope, acceptance criteria and verification. End the turn and wait for explicit approval of this version of the plan. Starting the skill or asking for the feature does not approve the resulting plan.
2. **Implement.** Once the user approves the plan and the current mode permits edits, delegate to the implementer. Give it only the approved scope and distinguish pre-existing changes from the requested edits. Use one writer at a time. If the implementer needs a user decision, bring that question to the main conversation before it proceeds. Preserve existing work. If the host is still in a non-editing mode, ask the user to switch modes rather than attempting an edit.
3. **Review.** Wait for the implementer to stop writing. Inspect the actual proposed changes and gather relevant checks. Delegate review to a separate reviewer in a fresh context. Review the current changes against the approved plan, including files added during this task. Keep a reference to the reviewed scoped changes, including new files, so they can be compared before acceptance.
4. **Wait for the user.** Report the round number, changed files, verification results, review findings and remaining questions. End the turn and wait, even if review found no issues. The user can accept the current result, request fixes, change scope, or stop. Never send review findings for a fix without the user's direction. If blockers remain and the user wants to accept them, make sure that decision explicitly covers the open blockers.
5. **Continue from the latest decision.** Send requested fixes within scope back to the implementer, then obtain a fresh review and wait again. Return to planning if the user's feedback changes the scope or accepted behavior. If feedback arrives during subagent work, acknowledge it when received and update or stop the affected work using the controls available in the harness. A status question alone leaves the current stage in place. Before accepting, re-check the scoped changes against the last reviewed version. If they differ, get a fresh review and a new user decision. On acceptance, summarize the result and any accepted open findings. On stop, report the current state and preserve the work already on disk.
