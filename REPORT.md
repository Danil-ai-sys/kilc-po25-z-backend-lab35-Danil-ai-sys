# Report, lab 35

**Name: Sobar Danil**
**Group: PO 25-Z**

## Links

- My `ci` PR (with the red and the green check): https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab35-Danil-ai-sys/pull/1
- My `v1.1` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab35-Danil-ai-sys/pull/2
- Release v1.1.0: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab35-Danil-ai-sys/releases/tag/v1.1.0
- My live address: https://danil-lab34-api.onrender.com

## Red and green

Which test failed when `/health` said `"fine"`? Copy its name and the `assert` line from the GitHub log:

tests/test_1_basics.py::test_health
assert r.json()["status"] == "ok"
AssertionError: assert 'fine' == 'ok'

How many seconds did the green run take on GitHub?

54 s

## The gate

| # | What happened | `/health` version | `/health` commit |
|---|---|---|---|
| 1 | After lab 34 code arrived here | — | d7107b9 |
| 2 | After the `v1.1` PR was merged | 1.1.0 | 8cca1b8 |
| 3 | After the rollback | — | e379980 |
| 1 | After lab 34 code arrived here | — | e379980 (d7107b9 was not deployed) |

## Questions

You merge a PR whose tests are red on `main`. What does Render do, and what do users see? Two sentences.

Render does not deploy that commit, because the tests on GitHub failed. Users keep using the last good version, which stays online.

Your v1.2.0 removes the `bio` field from the users table with a migration, and then you roll back to v1.1.0. What breaks, and why? Two sentences.

The v1.1.0 code still expects the `bio` column, so requests that read or write users fail with a 500 error. A rollback changes only the code, not the database, so the column stays removed.

Next fix to your API: which number of the version changes, and why? (bug fix / new route / a field renamed)

A bug fix changes PATCH (1.1.1), because nothing new is added and old clients work as before.
