# Project 01 - Market Watch Dashboard

## Purpose

A React + TypeScript portfolio project aimed at Binance and WorldQuant-style frontend interviews.

## Product Scope

Build a dashboard for monitoring crypto or equity symbols with realtime-like updates, search, filtering, sorting and detail panels.

## Required Features

- Market table with symbol, price, change, volume and last updated time.
- Search by symbol and name.
- Sort by price, change and volume.
- Watchlist add/remove.
- Detail drawer with simple sparkline and recent updates.
- Simulated websocket stream with throttled UI updates.
- Loading, empty and error states.
- Responsive layout for desktop and mobile.
- Accessible keyboard navigation for table rows and controls.

## Engineering Requirements

- React + TypeScript.
- Pure utility functions for sorting, filtering and formatting.
- At least 10 unit tests.
- At least 5 component/integration tests.
- At least 1 Playwright E2E flow.
- README with architecture decisions and tradeoffs.

## Stretch Goals

- Virtualized rows for large market lists.
- Persist watchlist in local storage.
- Add a small NodeJS mock API.
- Add CI workflow for lint, test and build.

## Interview Talking Points

- Why state is split between UI state, derived data and stream data.
- How to avoid excessive rerenders from frequent updates.
- How tests cover business behavior.
- Accessibility choices for table and drawer interactions.
- Where AI tools helped and how results were verified.
