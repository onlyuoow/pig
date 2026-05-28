# Growth Tracker Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a lightweight daily growth tracker that records 1 to 3 action items and generates a specific summary of progress plus one smallest next step.

**Architecture:** Use a small Vite + React + TypeScript frontend with local browser storage. Keep entry storage, reflection generation, and date grouping in small pure modules so the UI stays simple and the logic is easy to test.

**Tech Stack:** Vite, React, TypeScript, Vitest, Testing Library, `localStorage`

---

### Task 1: Scaffold the app shell

**Files:**
- Create: `package.json`
- Create: `tsconfig.json`
- Create: `vite.config.ts`
- Create: `index.html`
- Create: `src/main.tsx`
- Create: `src/App.tsx`
- Create: `src/styles.css`
- Create: `tests/app-shell.test.tsx`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import App from "../src/App";

describe("app shell", () => {
  it("renders the daily prompt", () => {
    render(<App />);
    expect(
      screen.getByText("What 1 to 3 things did you actually do today?"),
    ).toBeInTheDocument();
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/app-shell.test.tsx`
Expected: FAIL because `package.json`, `vitest`, or `src/App.tsx` is missing.

**Step 3: Write minimal implementation**

```tsx
export default function App() {
  return <main>What 1 to 3 things did you actually do today?</main>;
}
```

Create the Vite app shell and wire up the React entrypoint.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/app-shell.test.tsx`
Expected: PASS

**Step 5: Commit**

```bash
git add package.json tsconfig.json vite.config.ts index.html src/main.tsx src/App.tsx src/styles.css tests/app-shell.test.tsx
git commit -m "chore: scaffold growth tracker app"
```

### Task 2: Add the daily entry domain model

**Files:**
- Create: `src/lib/types.ts`
- Create: `src/lib/entries.ts`
- Create: `tests/entries.test.ts`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { createDailyEntry } from "../src/lib/entries";

describe("createDailyEntry", () => {
  it("keeps 1 to 3 trimmed action items and optional metadata", () => {
    expect(
      createDailyEntry({
        date: "2026-05-28",
        entries: ["  built landing page  ", " reviewed AI notes "],
        blocker: "stuck on naming",
        mood: "tired",
      }),
    ).toEqual({
      date: "2026-05-28",
      entries: ["built landing page", "reviewed AI notes"],
      blocker: "stuck on naming",
      mood: "tired",
    });
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/entries.test.ts`
Expected: FAIL because `createDailyEntry` does not exist.

**Step 3: Write minimal implementation**

```ts
export function createDailyEntry(input: DailyEntryInput): DailyEntry {
  return {
    date: input.date,
    entries: input.entries.map((entry) => entry.trim()).filter(Boolean).slice(0, 3),
    blocker: input.blocker?.trim() || undefined,
    mood: input.mood?.trim() || undefined,
  };
}
```

Define the `DailyEntry` and `DailyEntryInput` types in `src/lib/types.ts`.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/entries.test.ts`
Expected: PASS

**Step 5: Commit**

```bash
git add src/lib/types.ts src/lib/entries.ts tests/entries.test.ts
git commit -m "feat: add daily entry model"
```

### Task 3: Add reflection generation logic

**Files:**
- Create: `src/lib/reflection.ts`
- Test: `tests/reflection.test.ts`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { buildReflection } from "../src/lib/reflection";

describe("buildReflection", () => {
  it("turns concrete actions into a growth summary and next step", () => {
    expect(
      buildReflection({
        date: "2026-05-28",
        entries: ["built a Codex prototype", "read AI notes for 20 minutes"],
        mood: "tired",
      }),
    ).toEqual({
      growthSummary:
        "You moved from ideas into action today by building a Codex prototype and spending focused time with AI notes.",
      emergingStrength: "You are practicing consistent follow-through even when your energy is limited.",
      nextSmallStep: "Write down the one feature you want to refine first tomorrow.",
    });
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/reflection.test.ts`
Expected: FAIL because `buildReflection` does not exist.

**Step 3: Write minimal implementation**

Implement `buildReflection` with deterministic template logic first:

```ts
export function buildReflection(entry: DailyEntry): DailyReflection {
  return {
    growthSummary: `You moved from ideas into action today by ${joinEntries(entry.entries)}.`,
    emergingStrength: inferStrength(entry),
    nextSmallStep: suggestNextStep(entry),
  };
}
```

Keep the first pass rule-based so tests are stable. AI-based generation can be layered on later.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/reflection.test.ts`
Expected: PASS

**Step 5: Commit**

```bash
git add src/lib/reflection.ts tests/reflection.test.ts
git commit -m "feat: add reflection generation"
```

### Task 4: Add local persistence for daily history

**Files:**
- Create: `src/lib/storage.ts`
- Test: `tests/storage.test.ts`

**Step 1: Write the failing test**

```ts
import { beforeEach, describe, expect, it } from "vitest";
import { loadEntries, saveEntry } from "../src/lib/storage";

describe("storage", () => {
  beforeEach(() => localStorage.clear());

  it("saves entries and loads them newest first", () => {
    saveEntry({ date: "2026-05-27", entries: ["read docs"] });
    saveEntry({ date: "2026-05-28", entries: ["built prototype"] });

    expect(loadEntries().map((entry) => entry.date)).toEqual([
      "2026-05-28",
      "2026-05-27",
    ]);
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/storage.test.ts`
Expected: FAIL because persistence helpers do not exist.

**Step 3: Write minimal implementation**

```ts
const STORAGE_KEY = "growth-tracker.entries";

export function saveEntry(entry: DailyEntry) {
  const entries = loadEntries().filter((item) => item.date !== entry.date);
  entries.push(entry);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(entries));
}
```

Also implement `loadEntries()` with JSON parsing and date sorting.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/storage.test.ts`
Expected: PASS

**Step 5: Commit**

```bash
git add src/lib/storage.ts tests/storage.test.ts
git commit -m "feat: add local history storage"
```

### Task 5: Build the entry form UI

**Files:**
- Create: `src/components/DailyEntryForm.tsx`
- Modify: `src/App.tsx`
- Modify: `src/styles.css`
- Test: `tests/daily-entry-form.test.tsx`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import App from "../src/App";

describe("daily entry form", () => {
  it("accepts up to three entries and shows the optional fields", () => {
    render(<App />);
    expect(screen.getByLabelText("Entry 1")).toBeInTheDocument();
    expect(screen.getByLabelText("Entry 2")).toBeInTheDocument();
    expect(screen.getByLabelText("Entry 3")).toBeInTheDocument();
    fireEvent.change(screen.getByLabelText("Entry 1"), {
      target: { value: "Built the first screen" },
    });
    expect(screen.getByLabelText("Blocker (optional)")).toBeInTheDocument();
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/daily-entry-form.test.tsx`
Expected: FAIL because the form UI does not exist.

**Step 3: Write minimal implementation**

Render:

- three entry inputs
- one optional blocker input
- one optional mood input
- one submit button

Keep the layout minimal and fast to use.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/daily-entry-form.test.tsx`
Expected: PASS

**Step 5: Commit**

```bash
git add src/components/DailyEntryForm.tsx src/App.tsx src/styles.css tests/daily-entry-form.test.tsx
git commit -m "feat: add growth entry form"
```

### Task 6: Show the generated reflection after save

**Files:**
- Create: `src/components/ReflectionCard.tsx`
- Modify: `src/App.tsx`
- Test: `tests/reflection-card.test.tsx`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import App from "../src/App";

describe("reflection output", () => {
  it("shows the summary, strength, and next step after submit", () => {
    render(<App />);
    fireEvent.change(screen.getByLabelText("Entry 1"), {
      target: { value: "Built the first screen" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Save today" }));

    expect(screen.getByText("Today's growth summary")).toBeInTheDocument();
    expect(screen.getByText(/You moved from ideas into action today/i)).toBeInTheDocument();
    expect(screen.getByText("Tomorrow's smallest step")).toBeInTheDocument();
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/reflection-card.test.tsx`
Expected: FAIL because submission does not yet produce visible reflection output.

**Step 3: Write minimal implementation**

On submit:

- normalize the entry
- save it to local state and storage
- build the reflection
- render a summary card with three sections

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/reflection-card.test.tsx`
Expected: PASS

**Step 5: Commit**

```bash
git add src/components/ReflectionCard.tsx src/App.tsx tests/reflection-card.test.tsx
git commit -m "feat: show daily growth reflection"
```

### Task 7: Add history view by date

**Files:**
- Create: `src/components/HistoryList.tsx`
- Modify: `src/App.tsx`
- Test: `tests/history-list.test.tsx`

**Step 1: Write the failing test**

```ts
import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import App from "../src/App";

describe("history list", () => {
  it("shows previously saved dates and their action entries", () => {
    localStorage.setItem(
      "growth-tracker.entries",
      JSON.stringify([{ date: "2026-05-28", entries: ["Built prototype"] }]),
    );

    render(<App />);

    expect(screen.getByText("Recent days")).toBeInTheDocument();
    expect(screen.getByText("2026-05-28")).toBeInTheDocument();
    expect(screen.getByText("Built prototype")).toBeInTheDocument();
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/history-list.test.tsx`
Expected: FAIL because history is not rendered.

**Step 3: Write minimal implementation**

Load saved entries on startup and render:

- date
- 1 to 3 saved action items
- saved reflection summary, if present

Keep newest dates first.

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/history-list.test.tsx`
Expected: PASS

**Step 5: Commit**

```bash
git add src/components/HistoryList.tsx src/App.tsx tests/history-list.test.tsx
git commit -m "feat: add growth history view"
```

### Task 8: Add fallback behavior and polish

**Files:**
- Modify: `src/lib/reflection.ts`
- Modify: `src/lib/storage.ts`
- Modify: `src/App.tsx`
- Test: `tests/fallbacks.test.ts`

**Step 1: Write the failing test**

```ts
import { describe, expect, it, vi } from "vitest";
import { buildReflection } from "../src/lib/reflection";

describe("fallback behavior", () => {
  it("returns a simple template summary when generation cannot infer detail", () => {
    expect(
      buildReflection({
        date: "2026-05-28",
        entries: ["Worked on project"],
      }),
    ).toEqual({
      growthSummary: "You showed up for your project today and kept it moving.",
      emergingStrength: "You are building consistency by returning to the work.",
      nextSmallStep: "Name the next concrete thing you want to touch tomorrow.",
    });
  });
});
```

**Step 2: Run test to verify it fails**

Run: `npx vitest run tests/fallbacks.test.ts`
Expected: FAIL because fallback copy is not yet defined.

**Step 3: Write minimal implementation**

Add:

- fallback summary templates for generic entries
- guards for empty submissions
- session-only fallback if `localStorage` access throws

**Step 4: Run test to verify it passes**

Run: `npx vitest run tests/fallbacks.test.ts`
Expected: PASS

**Step 5: Run the full test suite**

Run: `npx vitest run`
Expected: PASS

**Step 6: Commit**

```bash
git add src/lib/reflection.ts src/lib/storage.ts src/App.tsx tests/fallbacks.test.ts
git commit -m "feat: add fallback behavior and polish"
```
