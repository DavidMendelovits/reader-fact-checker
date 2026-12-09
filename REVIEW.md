# Review rules

Read by `/code-review` on every run, in CI and locally.

## Always check

- `api/_lib/guard.ts` stays in front of every `/api` route: access code, rate limit, body size. A new route without it is a bug.
- No vendor key reaches the browser or the phone bundle. Keys live in server env only.
- Spend: a change that adds or loops vendor calls needs a limit or a meter entry (`meter.ts`, `clientMeter.ts`).
- Readwise writes: a highlight is one complete thought; retries must not create duplicates; removing a highlight removes it in Readwise too.
- The Readwise token stays on the client and rides with each request. The server never stores it.
- `.env.e2e` holds only fake provider names. Any real key in a committed file is a blocker.
- Tests: behavior changes come with a test in the matching `*.test.ts`.

## Skip

- Style and naming nits unless they hide a bug.
