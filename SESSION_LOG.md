# Session log
<!-- last_commit: a44996607197e370ca3b7bebdc7e5013c7ffc51b -->

Append-only. One entry per work session, newest at the bottom. This exists
because work on this project happens across different machines, IDEs, and
tool sessions that don't share memory with each other -- this file is the
one thing that does.

**Mode: solo.** Just your own running notes -- first person, informal is fine.

---
## 2026-11-16

<!-- TODO: what happened, what was decided, what's unresolved/next. -->

Commits since last entry:
```
a449966 2026-09-17 Run the test suite in CI
991b335 2026-08-25 Build autonomous fact-checking agent: claim decomposition, multi-step evidence loop, NLI stance detection, credential-free offline fallback
```

---

## 2026-12-02

Engineering loop run by Claude (standard depth: baseline tests, UI and backend start check, ruff bug-class lint, passive secrets scan).

- Tests: **PASS** `pytest` - 15 passed, 5 warnings in 33.03s
- UI/backend: PASS: starts through the launcher and renders (ZERO spec)
- Changed: 
  - removed unused module-level imports in `src/agent.py` (tests re-run, passing)
- Nothing committed. Report: `C:\Projects\engineering\projects\fact-checking-agent.md`

---

## 2026-12-03 (Phase D remediation)

Fix by Claude, approved by the user.

- Defect (Medium) fixed: GET /samples/<name> returns JSON {name, text}, like every other endpoint, so LOAD SAMPLE fills the claim box.
- Files: `ui.py` (+3 / -1). Patch: `engineering/evidence/phaseD/remediation/`.
- Regression test `tests/test_ui_samples.py`: fails on the old code (1 failed, 1 passed on the old ui.py), passes on the fix.
- Suite `python -m pytest -q tests`: 15 passed -> 17 passed. Phase D: FAIL (5/6 scenarios) -> PASS (6/6 scenarios).
- Earlier uncommitted work preserved. Nothing committed.
- Report: `C:\Projects\engineering\PHASE_D_REMEDIATION.md`

---
