# Risk classifier

Read by the "Claude review" workflow for every PR that touches no high-risk path.

## The product

readwithme: a voice-first reader. Web app on Vercel with serverless routes in `api/`, and an Expo phone app in `mobile/`. The routes call paid model, search and speech vendors with this deployment's keys. Users can connect a Readwise token; highlights are written back to Readwise.

## Where a mistake costs the most

- Spend: anything that changes how often or how much the vendors get called
- Readwise: writing, changing or deleting a user's highlights or documents
- Narration and voice: a regression here breaks the core loop of the app
- Data a user keeps: saved positions, highlights, conversations

## Rating

- **medium:** changes behavior a user can see or hear, changes a vendor call, touches Readwise, changes saved data, or adds or upgrades a dependency (a version bump alone is low)
- **low:** everything else, such as copy, styles, tests only, docs, refactors with no behavior change
- When both could fit, pick medium.
