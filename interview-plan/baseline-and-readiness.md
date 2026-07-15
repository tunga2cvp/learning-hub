# Baseline And Readiness Gate

Last updated: 2026-07-15

## Current Baseline

This is the honest starting point:

- React: not confident; only limited production exposure at FPT.
- JavaScript utilities: cannot yet implement common utilities such as `debounce`, `throttle`, `Promise.all` or `LRU cache` from memory.
- LeetCode / DSA: zero baseline.
- Frontend testing: no current frontend testing experience.
- Frontend system design: no current confidence.
- CI/CD: good.
- SQL/Linux: weak.
- English interview: most uncomfortable with live coding while speaking.
- Application timing: apply again only when genuinely ready.

## What This Means

Do not start with mock interviews for Binance or WorldQuant yet. The right plan is foundation-first:

1. Learn React by building small working interfaces.
2. Learn JavaScript utility implementation before LeetCode-heavy practice.
3. Start DSA from absolute basics, not medium/hard problems.
4. Add testing only after simple React components exist.
5. Delay frontend system design until there is enough implementation experience to discuss.
6. Use your CI/CD strength as an advantage later, but do not let it hide frontend gaps.

## Readiness Levels

### Level 0 - Current

You are here.

Signs:

- Need reference material for most React tasks.
- Cannot implement JS utilities confidently.
- No DSA habit.
- No frontend testing proof.
- Live coding in English feels unsafe.

Main goal:

- Build learning rhythm and remove fear of blank-page coding.

### Level 1 - Frontend Foundation

Target time: 4-6 weeks.

You are ready to leave Level 1 when you can:

- Build a React searchable/sortable list without following a tutorial.
- Explain `useState`, `useEffect`, `useRef` and cleanup in simple English.
- Implement `debounce` and `throttle` with notes.
- Solve 10 easy array/string/hash-map problems.
- Write 3-5 unit tests for pure functions.
- Explain one MB Bank project in English for 2 minutes.

Do not apply yet.

### Level 2 - Interview Basics

Target time: 6-10 more weeks.

You are ready to leave Level 2 when you can:

- Build a React data table with loading, empty, error, search, sort and pagination.
- Implement `Promise.all`, `LRU cache`, basic event emitter and retry function.
- Solve 30 easy and 15 medium problems with notes.
- Write React Testing Library tests for user interactions.
- Explain stale requests, cancellation and rerender issues.
- Do one 30-minute live coding session in English without freezing.

You can start applying to easier React/frontend roles here, but not WorldQuant yet.

### Level 3 - Target Role Ready

Target time: 3-5 more months from current baseline, depending on consistency.

You are ready for WorldQuant-like frontend roles when you can:

- Ship the market-watch dashboard with tests and a polished README.
- Solve common medium DSA problems: sliding window, binary search, top K, LRU, tree DFS/BFS.
- Make partial progress on DP problems such as edit distance with explanation.
- Discuss frontend system design for a realtime data dashboard.
- Write basic SQL queries with joins, aggregation and pagination.
- Read logs and explain a frontend-to-backend debugging workflow.
- Complete a 60-minute mock interview in English with coding and discussion.

This is the earliest point where reapplying to WorldQuant-like roles becomes rational.

### Level 4 - Strong Candidate

Target time: 6-9 months from current baseline if training is consistent.

You are strong when you can:

- Solve most frontend coding tasks without panic.
- Handle medium DSA under time pressure.
- Design and test data-heavy React UIs.
- Explain tradeoffs clearly in English.
- Show a public portfolio project with CI and tests.
- Defend the CV without exaggeration.

Apply broadly at this level.

## Revised Study Order

### Month 1 - React And JavaScript Comfort

Focus:

- React basics.
- TypeScript basics.
- JavaScript utility functions.
- Very easy DSA.

Avoid:

- DP hard problems.
- Full system design.
- Over-polishing CV.

Deliverables:

- 5 small React components.
- `debounce`, `throttle`, `once`, `memoize`.
- 10 easy DSA solutions with notes.
- 1 English self-intro recording.

### Month 2 - Data UI And Testing

Focus:

- Data table UI.
- Unit tests.
- React Testing Library.
- Easy-to-medium DSA.

Deliverables:

- Search/sort/paginate table.
- 10 unit tests.
- 5 component tests.
- `Promise.all`, `retry`, `LRU cache`.
- 20 more DSA problems.

### Month 3 - Portfolio Project

Focus:

- Market-watch dashboard.
- Simulated realtime updates.
- Testing and README.
- English live coding practice.

Deliverables:

- Working dashboard.
- Watchlist and detail drawer.
- At least one E2E test.
- README with architecture notes.
- Two 30-minute mock live-coding sessions.

### Month 4 - Interview Expansion

Focus:

- Frontend system design.
- SQL/Linux basics.
- More medium DSA.
- Behavioral stories.

Deliverables:

- 3 system design writeups.
- 10 SQL exercises.
- 20 medium DSA attempts.
- 6 STAR stories in English.

## Weekly Minimum Plan

Use this if work is busy:

- 2 sessions React/TypeScript.
- 2 sessions JavaScript utility or DSA.
- 1 session testing.
- 1 session English explanation.
- 1 short weekly review.

Each session can be 45-60 minutes. Consistency matters more than heroic weekends.

## Apply Again When

Do not apply again just because the CV looks better. Apply when at least these are true:

- You can build a small React feature without tutorial dependency.
- You can implement `debounce`, `throttle` and `Promise.all`.
- You have solved at least 45 DSA problems total, including 15 medium attempts.
- You have a tested React project in the repo or GitHub.
- You can do live coding in English for 30 minutes without shutting down.
- You can explain why an Angular-heavy engineer can succeed in a React role.

## Biggest Risk

The biggest risk is not rejection. It is applying again with a nicer CV but the same interview readiness. The target is to become harder to reject technically, not only better-packaged.
