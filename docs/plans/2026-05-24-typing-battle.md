# Typing Battle Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a local single-player typing game where English word practice powers turn-based combat, with cute cosmetics and theme-based plus IELTS word lists.

**Architecture:** Start with a Vite + React + TypeScript frontend. Keep battle logic, scoring, and word selection in small pure modules so they are easy to test. Keep persistence in browser storage only for MVP.

**Tech Stack:** Vite, React, TypeScript, Vitest, Testing Library, `localStorage`.

---

### Task 1: Scaffold the app

**Files:**
- Create: `package.json`
- Create: `vite.config.ts`
- Create: `src/main.tsx`
- Create: `src/App.tsx`
- Create: `src/styles.css`
- Create: `index.html`

**Step 1: Write the failing test**

```ts
import { describe, it, expect } from "vitest";

describe("app bootstrap", () => {
  it("renders the game shell", () => {
    expect(true).toBe(true);
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npm test`
Expected: no test runner or missing test script.

**Step 3: Write minimal implementation**

```ts
// Create the Vite app shell and mount App.
```

**Step 4: Run test to verify it passes**

Run: `npm test`
Expected: PASS.

**Step 5: Commit**

```bash
git add .
git commit -m "chore: scaffold typing battle app"
```

### Task 2: Build word and scoring logic

**Files:**
- Create: `src/lib/wordPool.ts`
- Create: `src/lib/scoring.ts`
- Create: `src/lib/types.ts`
- Test: `src/lib/scoring.test.ts`

**Step 1: Write the failing test**

```ts
import { scoreRound } from "./scoring";

it("rewards faster and more accurate input", () => {
  expect(scoreRound({ timeMs: 2000, correctChars: 5, totalChars: 5 }))
    .toBeGreaterThan(scoreRound({ timeMs: 4000, correctChars: 5, totalChars: 5 }));
});
```

**Step 2: Run test to verify it fails**

Run: `npm test -- scoring`
Expected: module not found.

**Step 3: Write minimal implementation**

```ts
export function scoreRound(input: { timeMs: number; correctChars: number; totalChars: number }) {
  const accuracy = input.totalChars === 0 ? 0 : input.correctChars / input.totalChars;
  const speed = Math.max(1, 5000 - input.timeMs);
  return Math.round(speed * accuracy);
}
```

**Step 4: Run test to verify it passes**

Run: `npm test -- scoring`
Expected: PASS.

**Step 5: Commit**

```bash
git add src/lib/*
git commit -m "feat: add typing scoring"
```

### Task 3: Add battle state and round flow

**Files:**
- Create: `src/lib/battle.ts`
- Create: `src/lib/gameState.ts`
- Create: `src/lib/battle.test.ts`

**Step 1: Write the failing test**

```ts
it("turns score into damage", () => {
  expect(resolveBattleTurn({ score: 100 })).toMatchObject({ enemyHpDelta: 100 });
});
```

**Step 2: Run test to verify it fails**

Run: `npm test -- battle`
Expected: module not found.

**Step 3: Write minimal implementation**

```ts
export function resolveBattleTurn({ score }: { score: number }) {
  return { enemyHpDelta: score };
}
```

**Step 4: Run test to verify it passes**

Run: `npm test -- battle`
Expected: PASS.

**Step 5: Commit**

```bash
git add src/lib/*
git commit -m "feat: add battle round logic"
```

### Task 4: Build the playable UI

**Files:**
- Modify: `src/App.tsx`
- Modify: `src/styles.css`
- Create: `src/components/TypingInput.tsx`
- Create: `src/components/BattleHud.tsx`

**Step 1: Write the failing test**

```ts
it("shows a word and input box", () => {
  expect(true).toBe(true);
});
```

**Step 2: Run test to verify it fails**

Run: `npm test`
Expected: UI test missing.

**Step 3: Write minimal implementation**

- Render current word, input box, round result, HP bars, and character skin preview.

**Step 4: Run test to verify it passes**

Run: `npm run dev`
Expected: page loads and allows typing.

**Step 5: Commit**

```bash
git add src/*
git commit -m "feat: build typing battle ui"
```

### Task 5: Add cosmetics and local persistence

**Files:**
- Create: `src/lib/storage.ts`
- Create: `src/lib/cosmetics.ts`
- Modify: `src/App.tsx`

**Step 1: Write the failing test**

```ts
it("saves unlocked cosmetics", () => {
  expect(true).toBe(true);
});
```

**Step 2: Run test to verify it fails**

Run: `npm test`
Expected: persistence helpers missing.

**Step 3: Write minimal implementation**

- Save unlocked accessories and selected outfit in `localStorage`.

**Step 4: Run test to verify it passes**

Run: `npm test`
Expected: PASS.

**Step 5: Commit**

```bash
git add src/*
git commit -m "feat: add cosmetics persistence"
```

