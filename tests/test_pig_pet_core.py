import sys
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from pig_pet.assets import load_manifest  # noqa: E402
from pig_pet.controller import PetController  # noqa: E402
from pig_pet.app import scale_dimensions  # noqa: E402
from pig_pet.launcher import build_vbs_launcher  # noqa: E402
import run_pig_pet  # noqa: E402


ASSET_ROOT = ROOT / "assets" / "pig_pet"


class ManifestLoaderTests(unittest.TestCase):
    def test_manifest_loader_reads_all_animation_groups(self) -> None:
        manifest = load_manifest(ASSET_ROOT)

        self.assertEqual((472, 438), manifest.canvas_size)
        self.assertEqual(
            {"idle", "walk_left", "walk_right", "sleep", "click_reactions"},
            set(manifest.animations),
        )
        self.assertEqual(4, len(manifest.animations["idle"].frames))
        self.assertTrue(manifest.animations["sleep"].frames[0].exists())

    def test_scale_dimensions_halves_canvas_for_mini_pet_mode(self) -> None:
        self.assertEqual((236, 219), scale_dimensions((472, 438), 0.5))


class PetControllerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.manifest = load_manifest(ASSET_ROOT)
        self.controller = PetController(
            manifest=self.manifest,
            start_position=(320, 640),
            random_seed=7,
            idle_duration_ms=600,
            walk_duration_ms=800,
            sleep_duration_ms=1200,
            frame_interval_ms=100,
        )

    def test_click_reaction_returns_to_idle_after_non_looping_animation(self) -> None:
        self.controller.trigger_click_reaction()
        self.assertEqual("click_reactions", self.controller.current_animation)

        for _ in range(5):
            self.controller.advance(100, screen_width=1920)

        self.assertEqual("idle", self.controller.current_animation)

    def test_walk_state_moves_position_over_time(self) -> None:
        self.controller.set_state("walk_right")
        start_x = self.controller.position[0]

        for _ in range(4):
            self.controller.advance(100, screen_width=1920)

        self.assertGreater(self.controller.position[0], start_x)


class LauncherTests(unittest.TestCase):
    def test_build_vbs_launcher_uses_hidden_pythonw_and_project_paths(self) -> None:
        script = build_vbs_launcher(
            pythonw_path=Path(r"C:\Python314\pythonw.exe"),
            run_script_path=Path(r"C:\Users\wenxiaoting\Documents\New project\run_pig_pet.py"),
            working_directory=Path(r"C:\Users\wenxiaoting\Documents\New project"),
        )

        self.assertIn('shell.CurrentDirectory = "C:\\Users\\wenxiaoting\\Documents\\New project"', script)
        self.assertIn(
            'quote = Chr(34)',
            script,
        )
        self.assertIn(
            'command = quote & "C:\\Python314\\pythonw.exe" & quote & " " & quote & "C:\\Users\\wenxiaoting\\Documents\\New project\\run_pig_pet.py" & quote',
            script,
        )
        self.assertIn(
            'shell.Run command, 0, False',
            script,
        )

    def test_smoke_test_mode_constructs_window_without_running_mainloop(self) -> None:
        class FakeRoot:
            def __init__(self) -> None:
                self.updated = False
                self.destroyed = False

            def update_idletasks(self) -> None:
                self.updated = True

            def destroy(self) -> None:
                self.destroyed = True

        class FakeWindow:
            def __init__(self) -> None:
                self.root = FakeRoot()
                self.run_called = False

            def run(self) -> None:
                self.run_called = True

        fake_window = FakeWindow()

        with patch.object(run_pig_pet, "create_window", return_value=fake_window):
            result = run_pig_pet.main(["--smoke-test"])

        self.assertEqual(0, result)
        self.assertTrue(fake_window.root.updated)
        self.assertTrue(fake_window.root.destroyed)
        self.assertFalse(fake_window.run_called)

    def test_normal_mode_runs_window(self) -> None:
        class FakeRoot:
            def update_idletasks(self) -> None:
                raise AssertionError("should not call update_idletasks in normal mode")

            def destroy(self) -> None:
                raise AssertionError("should not destroy root in normal mode")

        class FakeWindow:
            def __init__(self) -> None:
                self.root = FakeRoot()
                self.run_called = False

            def run(self) -> None:
                self.run_called = True

        fake_window = FakeWindow()

        with patch.object(run_pig_pet, "create_window", return_value=fake_window):
            result = run_pig_pet.main([])

        self.assertEqual(0, result)
        self.assertTrue(fake_window.run_called)


if __name__ == "__main__":
    unittest.main()
