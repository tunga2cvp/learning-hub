# Question Bank From Public Interview Reviews

Last researched: 2026-07-15

This file turns public interview reviews and similar frontend interview patterns into a practical practice bank. Treat it as probability-weighted prep, not a leaked question list.

## Source Quality Labels

- Directly reported: appears in a public interview review or review snippet.
- JD-derived: inferred from the specific Binance or WorldQuant job description.
- Similar frontend pattern: common in frontend interviews and consistent with the role, but not confirmed for this exact role.

## Sources Checked

- Binance Frontend Engineer Glassdoor: reports phone interview and skills test as common stages for frontend engineer candidates, plus one review mentioning initial coding test, technical experience deep dive and live coding/technical implementation.
- Binance Frontend Engineer Glassdoor Singapore / regional snippets: reports staircase problem, debounce function, CSS width/height, custom select dropdown design, browser cache and negotiated cache.
- Binance BAP Glassdoor: a BAP product-manager review says the interview quickly tested crypto/trading knowledge.
- Interview.tw Binance Frontend Engineer reviews: reports debounce optimization under CPU load, live coding throttle, React hooks/useEffect and JavaScript questions.
- Binance BAP job description mirror: TS, React, NodeJS, frontend product maintenance, cross-functional collaboration, AI tools, fast learning and 5-day/week availability.
- WorldQuant Glassdoor: reports common stages including phone interview, one-on-one interview, skills test, presentation and IQ test; public snippets mention edit distance, previous work, scenario questions and a fairly easy live code question.
- WorldQuant job mirrors: React required, HTML/CSS/JS/TS, UI/UX, algorithms/data structures/debugging, testing, CI/CD/Git/Linux and SQL.
- Front End Interview Handbook 2026: frontend interview formats commonly include JavaScript coding, UI coding, algorithmic coding, quiz/trivia and system design.

## Most Likely Interview Shape

### Binance BAP / Frontend

Likely flow:

1. HR or recruiter screen.
2. Online coding or short skills test.
3. Technical interview with live coding and frontend fundamentals.
4. Behavioral/culture/availability discussion.

High-probability topics:

- JavaScript utility implementation: debounce, throttle, Promise helpers.
- React fundamentals: hooks, `useEffect`, state modeling.
- CSS/browser fundamentals: layout sizing, cache, dropdown/select component.
- Basic algorithm problem: staircase/climbing stairs style DP or recursion.
- Crypto/product awareness: trading UI basics, market list, wallet/order concepts.
- AI-tool usage and learning speed, because the BAP JD explicitly mentions it.

### WorldQuant Frontend Developer

Likely flow:

1. Recruiter/phone screen.
2. Coding or skills test.
3. Technical one-on-one: algorithms + frontend/React + past work.
4. Possible presentation/system-design discussion.
5. Behavioral and ownership questions.

High-probability topics:

- Algorithmic coding: dynamic programming, edit distance, arrays/maps, top K, binary search.
- React + TypeScript production questions.
- Testing strategy: unit, integration, E2E.
- Debugging and performance in data-heavy UIs.
- UI/UX fundamentals: responsive, accessible, cross-browser implementation.
- SQL/Linux/CI/CD basics, because the JD names them.
- Previous work and problem-solving stories.

## Binance Practice Questions

### Directly Reported Or Close To Reported

1. Implement `debounce(fn, delay)` in JavaScript.
2. Implement `throttle(fn, delay)` in JavaScript.
3. If CPU is busy and a debounced task must run sooner, how would you optimize or redesign it?
4. Solve a staircase/climbing-stairs problem.
5. Explain `useEffect`: dependencies, cleanup and common bugs.
6. Design a custom select/dropdown component.
7. How do you calculate the width or height of a `div` in CSS/DOM?
8. What is browser cache?
9. What is negotiated cache / cache validation?
10. What was your most technically challenging project?

### JD-Derived For Binance BAP

1. Build a small React market list with search, sort and loading/error states.
2. How would you maintain an existing frontend product while adding new UI features?
3. How do you collaborate with product, local teams, security, IT and infrastructure?
4. Tell me about a time you learned a new frontend technology quickly.
5. How do you use AI tools in development, and how do you verify the output?
6. Why are you applying to an accelerator program with your current experience?
7. Explain a crypto exchange screen you use or understand: market list, order book, wallet, risk warning.
8. How would you debug a UI issue that only happens in production?
9. How would you handle frontend errors and user reporting?
10. Are you available 5 days per week for 3-6 months, and what outcome do you want from the program?

### Similar Frontend Pattern

1. Implement `Promise.all`.
2. Implement `Array.prototype.map` or `filter`.
3. Build autocomplete with debounced API search.
4. Build a tab component with keyboard support.
5. Explain event loop, microtasks and macrotasks.
6. Explain closure and `this`.
7. Explain React controlled vs uncontrolled components.
8. Explain SSR, hydration and when they matter.
9. Optimize a slow React list.
10. Design a realtime price ticker UI.

## WorldQuant Practice Questions

### Directly Reported Or Close To Reported

1. Solve edit distance.
2. Tell me about a major issue you encountered and how you solved it.
3. Walk me through your previous work experience.
4. How would you act in a difficult engineering scenario?
5. Solve a live coding question and explain your approach clearly.

### JD-Derived For WorldQuant Frontend

1. Build a React + TypeScript data table with sorting, filtering and pagination.
2. How would you design a dashboard for researchers to monitor signal quality?
3. How would you test a complex frontend workflow end to end?
4. What is your testing pyramid for a React application?
5. How do you prevent excessive rerenders in a realtime data UI?
6. How do you debug a production issue involving frontend, API and logs?
7. Explain responsive and accessible design for a custom dropdown or table.
8. How would you structure a frontend app that consumes frequently changing market data?
9. What SQL query would you write to calculate daily active users?
10. How would you use Git and CI/CD to protect a frontend codebase?

### Algorithm Questions To Prioritize

1. Edit distance.
2. Longest increasing subsequence.
3. Longest common subsequence.
4. Top K frequent elements.
5. Merge K sorted lists or streams.
6. Sliding window maximum.
7. LRU cache.
8. Binary search over answer.
9. Tree DFS/BFS traversal.
10. Detect cycle in a dependency graph.

### React And Frontend Questions To Prioritize

1. Explain React rendering and reconciliation at a practical level.
2. When should state be local, global or server-cache state?
3. How do you handle stale API responses?
4. How do you cancel or ignore outdated requests?
5. How do you type API responses in TypeScript?
6. How do you design error, loading and empty states?
7. How would you virtualize a large table?
8. How do you profile and optimize a slow component?
9. How do you test realtime UI updates?
10. How would you migrate an Angular/RxJS pattern to React hooks?

## Behavioral Questions

Use STAR format, but keep answers concrete and engineering-heavy.

1. Tell me about the BIZ 2.0 component library work.
2. Tell me about a time you disagreed with design or product.
3. Tell me about a time you reviewed another developer's code and improved quality.
4. Tell me about a production issue you debugged.
5. Tell me about a time you had to learn quickly.
6. Tell me about a feature where you had ownership from requirement to delivery.
7. Tell me about a tradeoff between speed and maintainability.
8. Tell me about a time you improved user experience.
9. Tell me about using AI tools responsibly.
10. Why move from Angular-heavy work to React-heavy roles?

## Mock Interview Set A - Binance

Duration: 60 minutes.

1. 5 minutes: self-introduction and why Binance/BAP.
2. 15 minutes: implement `debounce` and discuss edge cases.
3. 15 minutes: React `useEffect` data fetching with stale request handling.
4. 10 minutes: custom select/dropdown design.
5. 10 minutes: crypto product awareness and AI-tool usage.
6. 5 minutes: candidate questions.

Pass bar:

- Correct debounce with clear `this`/args behavior.
- Knows `useEffect` cleanup and stale response handling.
- Can discuss keyboard/focus for dropdown.
- Does not overclaim crypto depth.

## Mock Interview Set B - WorldQuant

Duration: 75 minutes.

1. 5 minutes: previous experience overview.
2. 25 minutes: edit distance or LRU cache.
3. 15 minutes: React data table design with performance concerns.
4. 10 minutes: testing strategy for the table.
5. 10 minutes: SQL/logging/debugging practical questions.
6. 10 minutes: behavioral problem-solving story.

Pass bar:

- Solves or makes strong progress on algorithm with complexity analysis.
- Mentions virtualization, memoization tradeoffs and update batching where relevant.
- Gives a real testing plan, not just "write unit tests".
- Can connect MB Bank experience to data-heavy product engineering.

## What This Means For Your Prep

Do not spend all time on React trivia. The observed pattern points to a mixed bar:

- Binance: frontend fundamentals + JS utility coding + crypto/product awareness + learning attitude.
- WorldQuant: algorithms + React production depth + testing/debugging + practical engineering breadth.

For your current profile, the highest-return prep is:

1. Implement debounce, throttle, Promise helpers and LRU cache from memory.
2. Practice edit distance and DP basics until you can explain the recurrence calmly.
3. Build the market-watch dashboard and test it.
4. Prepare English stories around your MB Bank component library and realtime support chat work.
5. Learn enough SQL/Linux to avoid looking purely UI-only.
