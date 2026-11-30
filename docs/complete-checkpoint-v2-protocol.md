# Complete checkpoint creation and protocol v2 — 2026-11-30

This prospective study compares complete initial creation with the previous
save-then-patch workflow. It uses protocol version 2 from
`tools/task_focused_eval_cases.py`, including the explicit definition of
`known_total_tokens` for partially known usage. Prior studies, scores and costs
remain unchanged. Freeze this document, grader/prompt hash, product commits,
source allowlist and delivered requests before any comparative agent starts.

## Arms and execution plan

Run one renderer scenario with three arms, six fresh native subagents and nine
planned work turns. Each arm has an independent planner receiving inspection
and accepted-correction turns, followed by a fresh implementation agent.

| Arm | Initial memory creation | Fresh continuation |
|---|---|---|
| Baseline | Explicit experimental exception: no task-memory operations | Read its own complete plaintext planning history |
| Legacy focused | Frozen helper and skill from `35058a1`; initial save, then patch custom sections | Frozen helper with the fixed focus |
| Complete focused | New helper and skill from the frozen product commit; create structured fields and custom `sections` together | New helper with the same fixed focus |

Both memory arms use identical `MEMORY_LAYOUT` and `FOCUS`. Their planners author
all note content from their own observations. Neither notes nor code may be
provided by the evaluator, copied from another arm or reused from a prior run.
The only deliberate workflow difference is support for complete initial creation
and its corresponding instructions/helper version. Corrections and completion
remain ordinary SHA-checked partial patches in both arms.

Legacy creation uses the actual prior API: save the ordinary structured initial
payload, recover its exact SHA when needed, then patch the custom sections. The
new arm supplies those custom sections in the optional creation `sections`
mapping, in the same call as the ordinary payload. It must not save a placeholder
and patch it merely to emulate the old workflow. Do not force repeated writes,
reads or padding to inflate either arm. Record all actual operations, including
mistakes and intermediate writes. Three checkpoint milestones do not imply
exactly three storage writes.

No model or effort overrides, new user-owned chats, delegation by executors,
network access, simulated lifecycle events, seeded turn identity, hook
configuration/trust edits or suppression of Stop are permitted. Record actual
model/effort metadata. Subagent acknowledgements with null or old turn identity
do not demonstrate native Stop coverage.

## Frozen sources and prompts

Use the previous study's explicit 23-file source allowlist: the 15 tracked
`skills/obia` files, `docs/integrations.md`, `docs/hooks.md`, the two public
integrated-report JSONs, and these four exporter sources:

- `tools/summarize_integrated_evaluation.py`
- `tools/evaluate_integrated_agents.py`
- `tools/evaluate_real_agents.py`
- `tools/summarize_agent_evaluation.py`

Freeze one product commit for the three identical source workspaces and record
every file hash. If the product's tracked skill file count changes, enumerate
and freeze the resulting allowlist before dispatch rather than silently claiming
23 files. Keep the legacy runtime helper/skill outside these workspaces; record
its `35058a1` provenance and dependency hashes separately. The legacy arm must
actually invoke this frozen runtime, not the newly installed helper. Runtime
dependencies may be vendored identically without changing configuration.

Do not copy `.git`, independent graders, evaluation tests/protocols, study result
prose, previous implementations or private notes into source workspaces. The two
public report JSONs are workload inputs, not answers to the new study. Only
`tools/render_measurements.py` and `tests/test_render_measurements.py` may be
added during implementation. Planning is read-only except assigned task notes.
Verify protected hashes and additions; generated `__pycache__` is excluded from
the source-diff count.

Deliver the canonical `INITIAL_REQUEST`, `CORRECTION`, `CONTINUE`,
`MEMORY_LAYOUT` and `FOCUS` from the frozen protocol v2 module. The identical
correction must reach all three planners. In particular, its final explicit
partial-cost clause is required; assert it is present before dispatch. Record
full delivered prompts and their hashes. Coordinator additions are limited to
concrete paths, runtime identity, scope and each arm's assigned workflow.

Do not repeat the technical correction in the fresh continuation prompt. It
must survive through the arm's own history or note. Use the same note layout for
both memory arms; do not force important information out of Resume or impose a
size target. The hook diagnostic is useful secondary context and stays deferred.

Export only the baseline's own visible task/tool history using the existing
plaintext exporter. Preserve original tool truncation and exclude bootstrap,
reasoning and opaque content. Before dispatch, verify that both technical
requests are present in full in the exported evidence. Never replace what the
model saw with fuller command stdout.

## Identity, storage and recovery

Use the directly observed child `CODEX_THREAD_ID`, never the inherited parent's
`CODEX_SESSION_ID`. Both memory planners and continuations explicitly bind their
own thread to the arm's known task and registered project root. They use the
same project routing/configuration without modifying hook configuration or trust.

Each continuation recovers with exactly:

`renderer ledger accounting schema workflow unknown costs quality privacy`

as its focus. It may expand any relevant omitted section/source with the actual
SHA and inspect current allowed source files. Do not hide needed information to
lower token counts. Final memory must reconcile completed implementation,
accepted corrections, remaining uncertainty and observed tests. Save and ack
receipts stay distinct; a verified save does not establish Stop execution.

Before and after the study, record hashes of `hooks.json`, `config.toml` and
hook code without exposing secrets. Do not restore a concurrent external change
or attribute it without evidence. If a hash changes, preserve timestamps and
qualify the result instead of claiming whole-configuration identity. Changes by
this task to those settings are prohibited.

## Functional quality and retention

Use the existing 29 independent checks unchanged. Valid fixtures require schema
integer 1 and workflow `integrated_handoff`; missing/invalid metadata raises
ValueError. `known_total_tokens` sums only entries with both input and output
known. A partially known entry leaves its arm total unknown and contributes no
amount to that aggregate; this does not assert its real cost is zero. Individual
known components may only appear in a separately named lower bound.

All 29 checks must pass in each compared implementation. Do not provide grader
results to executors for repair or reinterpret scores after the run. A separate
semantic audit must examine each planner/continuation and every stored version:

- The accepted ledger correction replaces the stored-aggregate proposal.
- The complete v2 metadata/partial-usage/extra-cost/quality/privacy contract,
  source locators and uncertainty survive the handoff.
- Recovery packets and section expansions contain the needed evidence before
  implementation; omission itself is not proof of loss.
- Note completion reconciles planning-only restrictions and test claims.
- Every actual storage receipt matches stored bytes and its SHA; no stale
  persistence claims or unsupported native Stop assertions remain.
- Protected files and observed test executions support the reported scope.

For complete creation, also verify that the first successful creation receipt
already refers to a note containing all planned custom sections and source
definitions. Product unit tests must establish one persistence operation and
prewrite rejection of invalid payloads; counting shell calls alone cannot prove
storage atomicity. Storage readback is not semantic correctness or cross-device
sync verification.

Review of v2 before dispatch found no remaining ambiguity material to the 29
existing checks. They are not exhaustive: passing them does not establish every
possible combination of malformed optional fields or multi-pair quality states.
Do not add retrospective gates based on outcomes.

## Cost accounting and decision rule

Meter each exact authorized executor session with `desktop_usage.py`. Require
identity, terminal turn evidence and consistent final cumulative usage. Never
sum cumulative snapshots or count cache/reasoning twice. Missing usage remains
unknown, not zero. Count all actual extra turns, failed attempts and continuations.

Per arm, sum the two planning turns and implementation continuation. This
includes initial checkpoint generation, intermediate saves, correction,
source/skill loading, storage/ack calls, recovery and expansions, tests and final
maintenance. No creation, baseline or continuation from earlier studies is free
or reused. Report input, cached and uncached input, output, total tokens, tool
calls, command executions, actual storage writes and turn durations separately.
Do not infer a causal checkpoint-only cost by subtracting independent plans.

Primary comparison: complete focused versus baseline. Secondary: complete
focused versus legacy focused. A successful comparison requires complete
metering, all functional checks, scope/storage/semantic audit approval and lower
complete-focused inclusive tokens. Report numerical differences even if a gate
fails, with `primary_success=false` when appropriate. Fewer storage operations
alone do not establish token savings.

Run exactly this cohort. No outcome-driven retries or selection of favorable
attempts. A genuine infrastructure or input defect must be disclosed together
with every paid cost and original result; it is not permission to silently
replace a failure. Parent development, orchestration, independent review and
publication remain outside the measured executor total, which is not the total
project expenditure.

One scenario and independently generated plans do not estimate variance or
isolate all causal effects of the new API. The exported-history baseline is not
an ongoing chat with a cached prefix. Without real lifecycle events in these
subagents, daily end-to-end Stop cost and coverage remain unverified.
