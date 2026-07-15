# 12-Week Frontend Interview Roadmap

This roadmap is designed for a frontend developer with strong Angular and banking product experience who needs stronger proof for React, testing, algorithms, frontend system design, SQL/Linux and English interview communication.

## Main Goal

After 12 weeks, you should have:

- A stronger English CV tailored for frontend roles.
- One React + TypeScript portfolio project with tests and a clear README.
- Enough algorithm practice to pass common frontend coding screens.
- Prepared answers for system design, product ownership and collaboration questions.
- Practical coverage for WorldQuant-style SQL, Linux, CI/CD and debugging expectations.
- A realistic view of role fit: WorldQuant-like frontend roles are the main target; Binance BAP is possible but less aligned because it is an accelerator/recent-graduate program.

## Weekly Rhythm

- Monday: React/TypeScript implementation.
- Tuesday: algorithms and JavaScript fundamentals.
- Wednesday: testing and debugging.
- Thursday: frontend system design or SQL/Linux.
- Friday: English interview practice and CV notes.
- Saturday: portfolio project build session.
- Sunday: review, refactor and write down lessons learned.

Daily minimum: 60 minutes.

Strong week: 8-10 focused hours.

## Phase 1 - Positioning And React Foundation

### Week 1 - CV, Story And Baseline

Outcome: know exactly what you are selling and what you must not overclaim.

Tasks:

- Read `cv/recruiter-notes.md` and adjust the CV if any bullet feels impossible to defend.
- Prepare 5 English stories: component library ownership, working with design, realtime chat/RSocket, production bug/debugging, learning React from Angular background.
- Build a tiny React + TypeScript sandbox with search, filter and sort.
- Solve 5 easy algorithm problems: arrays, strings, maps.
- Write one page: "Why I am a frontend developer, not just an Angular developer."

Pass criteria:

- You can explain every CV bullet without hesitation.
- You can build a simple controlled input and filtered list in React from memory.

### Week 2 - React Core Patterns

Outcome: become comfortable with React vocabulary in interviews.

Tasks:

- Practice `useState`, `useEffect`, `useRef` and custom hooks.
- Convert one Angular-style service/RxJS flow into a React hook.
- Build loading, empty, error and success states for a data table.
- Solve 5 algorithm problems: two pointers, sliding window, frequency map.
- Record yourself answering: "React state vs Angular services and RxJS."

Pass criteria:

- You can explain effect cleanup and stale request handling.
- You can model UI state without reaching for global state too early.

### Week 3 - TypeScript And UI Fundamentals

Outcome: make TypeScript and UI detail look deliberate.

Tasks:

- Practice discriminated unions for loading/success/error states.
- Build a custom select or combobox with keyboard navigation.
- Review semantic HTML, focus management and basic ARIA.
- Solve 5 algorithm problems: stack, queue, binary search basics.
- Write interview notes for accessibility in custom components.

Pass criteria:

- You can explain why accessibility is engineering, not decoration.
- You can type component props and API responses cleanly.

## Phase 2 - Portfolio Project And Testing Proof

### Week 4 - Market Watch Dashboard Skeleton

Outcome: start a public proof point that targets finance frontend roles.

Tasks:

- Create the React + TypeScript project for `practice/projects/01-market-watch-dashboard.md`.
- Implement layout, market table, search and sorting.
- Add pure utility functions for filter, sort and format.
- Add at least 6 unit tests.
- Solve 4 algorithm problems: sorting, prefix sums, binary search.

Pass criteria:

- The app runs locally and the table workflow is usable.
- Tests cover sorting/filtering behavior, not implementation details.

### Week 5 - Realtime Updates And Performance

Outcome: show you can handle data-heavy UI, not only static screens.

Tasks:

- Add simulated websocket updates.
- Add throttled or batched rendering for price updates.
- Add watchlist add/remove.
- Write notes explaining rerender strategy.
- Solve 5 algorithm problems: heap/top K, maps, event stream style problems.

Pass criteria:

- You can explain how frequent updates avoid making the UI slow.
- The watchlist works under changing market data.

### Week 6 - Component And Integration Tests

Outcome: create credible testing evidence for React roles.

Tasks:

- Add React Testing Library tests for search, sort, watchlist and error state.
- Add API loading/error simulation.
- Write test names in business language.
- Practice one debugging session from a failing test.
- Solve 4 algorithm problems and explain each aloud.

Pass criteria:

- At least 10 unit tests and 5 component/integration tests pass.
- You can explain what you intentionally did not test.

### Week 7 - E2E, CI And README

Outcome: turn the project from a toy into interview evidence.

Tasks:

- Add one Playwright E2E flow.
- Add lint/test/build scripts.
- Add a GitHub Actions CI file if the repo is pushed to GitHub.
- Write the project README: architecture, tradeoffs, testing, future work.
- Update CV with the project only if it is actually working.

Pass criteria:

- A recruiter or interviewer can open the README and understand the project in 2 minutes.
- You can run one command to verify the project.

## Phase 3 - Interview Depth

### Week 8 - Frontend System Design

Outcome: answer design questions like a product engineer.

Tasks:

- Prepare answers for market-watch dashboard, component library adoption and realtime support chat.
- Practice the template in `practice/frontend-system-design/README.md`.
- Draw data flow, state ownership and failure states for one design.
- Solve 4 medium algorithm problems.

Pass criteria:

- Your answers start with user/workflow clarification, not components.
- You mention performance, accessibility, observability and testing naturally.

### Week 9 - Algorithms And JavaScript Runtime

Outcome: reduce coding-screen risk.

Tasks:

- Review event loop, microtasks, promises, cancellation and debouncing.
- Solve 8 problems: sliding window, stack, binary search, tree DFS/BFS, top K.
- Implement debounce, throttle, LRU cache and virtualized visible range.
- Do one 45-minute timed coding session.

Pass criteria:

- You can talk while solving without going silent for too long.
- You can identify time and space complexity.

### Week 10 - SQL, Linux And Debugging

Outcome: cover WorldQuant's backend-adjacent expectations.

Tasks:

- Practice SQL joins, group by, having, daily aggregation and pagination.
- Practice reading logs with `rg`, checking ports/processes and environment variables.
- Write a debugging story involving frontend, API and logs.
- Solve 4 SQL prompts from `practice/sql-linux/README.md`.

Pass criteria:

- You can write simple SQL without panic.
- You can describe a practical production-debugging workflow.

## Phase 4 - Mock Interviews And Application Package

### Week 11 - Mock Loop

Outcome: expose weak spots before real interviews.

Tasks:

- Do one React coding mock.
- Do one algorithm mock.
- Do one frontend system design mock.
- Do one behavioral mock in English.
- Revise CV bullets based on what you can defend strongly.

Pass criteria:

- You have a list of weak answers and fixes.
- You can explain your MB Bank work without sounding vague or internal-only.

### Week 12 - Final Polish And Applications

Outcome: ship a believable application package.

Tasks:

- Finalize CV in `cv/nguyen-thanh-tung-frontend-cv.md`.
- Finalize project README and test status.
- Prepare company-specific CV variants if needed.
- Prepare a short cover message for WorldQuant-like frontend roles.
- Run one final mock interview.

Pass criteria:

- CV, GitHub project and interview stories tell the same story.
- You are not relying on exaggerated React claims.

## Priority Order

If time is short, do this order:

1. React + TypeScript portfolio project.
2. Testing proof for that project.
3. WorldQuant-focused CV tuning.
4. Algorithms and JavaScript runtime practice.
5. System design stories from your real MB Bank work.
6. SQL/Linux basics.
7. Binance BAP-specific positioning.

## Honest Risk Register

- React depth is the biggest practical gap for React-required roles.
- Testing evidence is currently missing and must be created through real work.
- Binance BAP may reject because of candidate band, even with a better CV.
- WorldQuant is more aligned, but they may screen hard on React and algorithms.
- A stronger CV without a project may improve ATS pass rate, but interview risk remains high.

## Weekly Review Questions

- What did I build that proves a claim in my CV?
- What can I explain in English better than last week?
- Which weak claim should be removed or replaced?
- Which topic still feels like memorization instead of understanding?
- What would an interviewer challenge me on?
