# Growth Tracker Design

**Goal:** Build a lightweight daily growth tracker that helps the user record 1 to 3 concrete learning or action items, then turns those facts into a short, specific summary of progress.

**Architecture:** Keep the product intentionally small. The user writes short factual entries about what they did today. The app stores entries by date, generates a concise growth reflection, and suggests one minimal next step for tomorrow. The first version prioritizes speed, clarity, and low emotional friction over feature depth.

**Product Shape:** A lightweight recorder, not a journaling app, task manager, or emotional companion.

---

## 1. Product Goals

- Help the user see concrete progress instead of spiraling into self-negation.
- Focus attention on learning and action, not vague positivity.
- Make daily reflection light enough to finish in under three minutes.
- Turn scattered actions into a clear sense of growth.

## 2. Core User Need

The user is prone to internal rumination and benefits more from visible evidence of effort than from open-ended emotional journaling. The app should help answer:

- What did I actually do today?
- What does that say about how I am changing?
- What is the smallest useful next step?

## 3. Recommended Approach

Use a lightweight recorder:

- Daily input: 1 to 3 short entries describing learning or action taken.
- Optional input: a brief blocker note and a one- or two-word mood tag.
- Daily output: a short growth summary, an inferred capability being built, and one smallest next step for tomorrow.

This keeps the experience grounded in facts while still letting AI reflect meaning back to the user.

## 4. Input Model

Required:

- `date`
- `entries`: 1 to 3 short action or learning items

Optional:

- `blocker`: one short note about where the user got stuck
- `mood`: one or two words such as `tired`, `calm`, or `frustrated`

## 5. Output Model

Each saved day should generate:

- `growthSummary`: 2 to 4 sentences that describe what moved forward
- `emergingStrength`: one sentence naming the capability being reinforced
- `nextSmallStep`: one concrete next action for tomorrow

The feedback must stay specific. It should describe what the user actually did rather than producing generic praise.

## 6. Interaction Flow

1. The user opens the tracker.
2. The screen asks one main prompt: `What 1 to 3 things did you actually do today?`
3. The user enters short factual items.
4. The user may optionally add a blocker note or a mood tag.
5. The system generates a short growth reflection.
6. The day is saved and can be revisited later.

Target interaction time: under three minutes.

## 7. MVP Scope

Include:

- Daily entry form
- AI-generated growth reflection
- One minimal next-step suggestion
- History by date

Exclude:

- Open-ended chat
- Heavy emotional analysis
- Social sharing
- Complex charts
- Full task management
- Romantic companion behavior

## 8. Writing and Feedback Style

The app should sound:

- clear
- grounded
- encouraging
- specific
- low-pressure

The app should avoid:

- empty praise
- therapy-like overanalysis
- guilt-inducing productivity language
- exaggerated positivity

## 9. Error Handling

- If the user submits no entries, do not generate reflection.
- If only one entry is present, still generate a complete but concise summary.
- If generation is unavailable, preserve the raw entry and fall back to a simple template summary.
- If storage is unavailable, degrade gracefully to session-only state.

## 10. Success Criteria

- The user can complete a daily entry quickly without emotional drag.
- The reflection feels accurate and concrete.
- Looking back at history makes progress visible.
- The product reinforces action and learning more than rumination.
