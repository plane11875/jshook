---
name: cdp-breakhook
description: CDP-only breakpoint debugging + hook injection toolkit for web runtime analysis. Use when you need to connect to an existing Chrome/Chromium CDP endpoint, set breakpoints, wait for Debugger.paused, inspect callFrames/scopeChain variables, evaluate expressions on call frames, inject runtime hooks, and extract hook records. Strictly does not launch a browser; requires --cdp connection.
---

# cdp-breakhook

CDP-only skill. No local browser launch, no multi-domain overhead.

## What this wraps (from jshook logic)

- `Debugger.setBreakpointByUrl` / `Debugger.setBreakpoint`
- `Debugger.paused` event waiting
- `callFrames` + `scopeChain` extraction
- `Runtime.getProperties` for scope variables
- `Debugger.evaluateOnCallFrame`
- hook injection + `window.__aiHooks` extraction

## Files

- Runner: `scripts/cdp_breakhook.js`
- Example plan: `assets/plan.breakhook.example.json`
- Example hook: `assets/hook.fetch.example.js`
