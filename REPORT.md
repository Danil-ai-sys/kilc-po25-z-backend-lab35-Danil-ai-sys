# Report, lab 34

**Name: Sobar Danil**
**Group: PO 25-Z**

## Links

- My `deploy` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab34-Danil-ai-sys/pull/1
- My live address: https://danil-lab34-api.onrender.com
- `/health` on Render, the whole answer: `{"status":"ok","redis":"ok","commit":"da999d1"}`

## The first deploy

Which lab's code did you bring (33, 32, 31 or 29)?

33.

Copy the two log lines where Alembic created your tables on Render:

Did the first deploy fail? If yes: the error line from the log, and what you changed. If not, write "no".

| # | What | Status |
|---|---|---|
| 1 | `POST` sign up from your phone | 201 |
| 2 | Log in with **Authorize** | OK |
| 3 | A new item | 201 |
| 4 | A classmate made an action on your item (their login) | No classmate available, tested with my second account (danil2), 201 |
| 5 | `/health` after 15 minutes without requests: how many seconds? | 42 s |

## Questions

Why does the app on Render use the Internal Database URL and not the External one? One sentence.

The app and the database are both inside Render in the same region, so the Internal URL is faster and the traffic does not go over the public internet.

You pushed the `Live:` line. How did you know, without the Render dashboard, that the new code was online? One sentence.

`/health` showed a new `commit` value, the first 7 characters of my last commit on GitHub.

A classmate uploaded an avatar yesterday; today it is gone, but their user and items are still there. Why? Two sentences.

Avatars are files in `uploads/`, and the disk of a free Render service is emptied on every deploy or restart. Users and items are rows in Postgres, a separate server that keeps its data.
