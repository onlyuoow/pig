# Pig Desktop Pet MVP Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a Windows desktop pet MVP that loads the pig animation frames, animates autonomously, supports click reactions and dragging, and can be launched locally.

**Architecture:** Keep the UI shell thin and move pet behavior into a small pure-Python controller so it can be tested without a windowing environment. Use Tkinter for the borderless transparent top-level window, Pillow for loading PNG frames, and the existing `assets/pig_pet/manifest.json` as the runtime asset index.

**Tech Stack:** Python 3.14, Tkinter, Pillow, unittest

---

### Task 1: Add core behavior tests

**Files:**
- Create: `C:\Users\wenxiaoting\Documents\New project\tests\test_pig_pet_core.py`

**Step 1: Write the failing test**

```python
def test_manifest_loader_reads_all_animation_groups():
    ...

def test_click_reaction_returns_to_idle_after_non_looping_animation():
    ...
```

**Step 2: Run test to verify it fails**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: FAIL because the runtime modules do not exist yet.

**Step 3: Write minimal implementation**

```python
def load_manifest(...):
    ...

class PetController:
    ...
```

**Step 4: Run test to verify it passes**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/test_pig_pet_core.py src/pig_pet
git commit -m "feat: add pig pet core behavior"
```

### Task 2: Add desktop window entrypoint

**Files:**
- Create: `C:\Users\wenxiaoting\Documents\New project\src\pig_pet\app.py`
- Create: `C:\Users\wenxiaoting\Documents\New project\src\pig_pet\__init__.py`
- Create: `C:\Users\wenxiaoting\Documents\New project\run_pig_pet.py`

**Step 1: Write the failing test**

```python
def test_photo_sequence_builds_from_manifest_frames():
    ...
```

**Step 2: Run test to verify it fails**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: FAIL because the app integration helpers are missing.

**Step 3: Write minimal implementation**

```python
class PigPetWindow:
    ...
```

**Step 4: Run test to verify it passes**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/pig_pet run_pig_pet.py
git commit -m "feat: add pig desktop pet window"
```

### Task 3: Smoke-check launcher

**Files:**
- Modify: `C:\Users\wenxiaoting\Documents\New project\run_pig_pet.py`

**Step 1: Write the failing test**

```python
def test_launcher_builds_app_without_starting_mainloop():
    ...
```

**Step 2: Run test to verify it fails**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: FAIL before the launcher helper is wired.

**Step 3: Write minimal implementation**

```python
def main():
    ...
```

**Step 4: Run verification**

Run: `python -m unittest tests.test_pig_pet_core -v`
Expected: PASS

Run: `python run_pig_pet.py --smoke-test`
Expected: exit 0 after constructing the window and loading assets without entering the main loop.

**Step 5: Commit**

```bash
git add run_pig_pet.py tests/test_pig_pet_core.py
git commit -m "chore: smoke-check pig desktop pet launcher"
```
