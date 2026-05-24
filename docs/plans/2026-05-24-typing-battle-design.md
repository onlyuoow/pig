# Typing Battle Design

**Goal:** Build a local single-player typing game where English word practice drives turn-based combat. Speed and accuracy both affect character power.

**Architecture:** Pure frontend first. Word lists, battle state, cosmetic unlocks, and progress all live in browser storage. The loop is: show word -> judge input -> settle turn -> update combat -> load next word. Start with fun and clarity before adding accounts, leaderboards, or cloud sync.

**Tech Stack:** Frontend framework TBD; local state management; `localStorage`; light animation and sound; theme word lists plus IELTS high-frequency words.

---

## 1. Product Goals

- Make 26-key practice less boring.
- Reinforce the idea that better typing means stronger combat.
- Teach English words at the same time, with themed words as the base and some IELTS words mixed in.

## 2. Core Loop

- Show one English word each round.
- The user types the word and submits it.
- The game calculates speed, accuracy, and combo.
- The battle engine converts that result into damage, defense, or skill effects.
- The round ends and the next word begins.

## 3. Main Modules

- Word library: theme-based word groups with IELTS tags.
- Input judging: per-character comparison, error tracking, speed and accuracy scoring.
- Battle engine: converts practice performance into combat output.
- Cosmetic system: cute clothes and accessories for the main character.
- Local storage: saves preferences, unlocked cosmetics, and best results.

## 4. Data Flow

- Pick a word from the active pool.
- User enters text and submits.
- Score the round.
- Update both combat state and UI feedback.
- Persist unlocks and settings locally.

## 5. Error Handling

- If the word pool is empty, fall back to a default beginner list.
- If input is empty, do not settle the round.
- If mobile focus is lost, restore input focus automatically.
- If local storage is unavailable, degrade to session-only play.

## 6. Testing Focus

- Word selection respects theme weights and IELTS mix.
- Speed, accuracy, and power conversion stay stable.
- Round settlement never crashes on bad input.
- The game still works when local storage fails.
