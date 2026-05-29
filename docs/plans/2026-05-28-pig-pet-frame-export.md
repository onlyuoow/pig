# Pig Pet Frame Export Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Export the pig desktop-pet sprite sheets into individual transparent PNG frames on a single normalized canvas size.

**Architecture:** Add one small Python utility that reads the generated sprite sheets, splits each sheet into four equal horizontal cells, trims each frame to its visible alpha bounds, then centers every frame on a shared output canvas. Emit a small JSON manifest so the desktop-pet app can consume frame groups without hand-counting files.

**Tech Stack:** Python 3.14, Pillow, local PNG assets

---

### Task 1: Add frame export utility

**Files:**
- Create: `C:\Users\wenxiaoting\Documents\New project\tools\export_pig_pet_frames.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

assert Path("assets/pig_pet/final/idle_sheet.png").exists()
```

**Step 2: Run test to verify it fails**

Run: `python -c "from pathlib import Path; assert Path(r'assets/pig_pet/final/idle_sheet.png').exists()"`
Expected: PASS because the source sheet already exists; then continue with implementation.

**Step 3: Write minimal implementation**

```python
def split_sheet_into_frames(...):
    ...

def normalize_frames(...):
    ...
```

**Step 4: Run utility to verify it passes**

Run: `python tools/export_pig_pet_frames.py`
Expected: individual frame PNG files under `assets/pig_pet/frames/` plus a manifest JSON file.

**Step 5: Commit**

```bash
git add tools/export_pig_pet_frames.py assets/pig_pet/frames assets/pig_pet/manifest.json
git commit -m "feat: export pig pet animation frames"
```

### Task 2: Verify exported assets

**Files:**
- Modify: `C:\Users\wenxiaoting\Documents\New project\assets\pig_pet\manifest.json`

**Step 1: Write the failing test**

```python
from PIL import Image

im = Image.open("assets/pig_pet/frames/idle/idle_01.png")
assert im.mode == "RGBA"
```

**Step 2: Run test to verify it fails**

Run: `python -c "from PIL import Image; Image.open(r'assets/pig_pet/frames/idle/idle_01.png')"`
Expected: fails before export; passes after export.

**Step 3: Write minimal implementation**

```python
{
  "canvas_size": [w, h],
  "animations": {...}
}
```

**Step 4: Run test to verify it passes**

Run: `python -c "from PIL import Image; im = Image.open(r'assets/pig_pet/frames/idle/idle_01.png'); print(im.mode, im.size)"`
Expected: `RGBA` and the shared normalized frame size.

**Step 5: Commit**

```bash
git add assets/pig_pet/manifest.json assets/pig_pet/frames
git commit -m "chore: verify pig pet frame exports"
```
