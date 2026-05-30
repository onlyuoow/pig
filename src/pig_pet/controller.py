from __future__ import annotations

import random
from dataclasses import dataclass

from .assets import SpriteManifest


@dataclass(frozen=True)
class FrameSnapshot:
    animation: str
    frame_index: int
    position: tuple[int, int]


class PetController:
    def __init__(
        self,
        *,
        manifest: SpriteManifest,
        start_position: tuple[int, int],
        footprint_size: tuple[int, int] | None = None,
        random_seed: int | None = None,
        idle_duration_ms: int = 1600,
        walk_duration_ms: int = 2200,
        sleep_duration_ms: int = 3400,
        frame_interval_ms: int = 140,
        walk_speed_px: int = 12,
    ) -> None:
        self.manifest = manifest
        self.footprint_size = footprint_size or manifest.canvas_size
        self.position = [start_position[0], start_position[1]]
        self.random = random.Random(random_seed)
        self.idle_duration_ms = idle_duration_ms
        self.walk_duration_ms = walk_duration_ms
        self.sleep_duration_ms = sleep_duration_ms
        self.frame_interval_ms = frame_interval_ms
        self.walk_speed_px = walk_speed_px

        self.current_animation = "idle"
        self.looping = True
        self.state_elapsed_ms = 0
        self.frame_elapsed_ms = 0
        self.frame_index = 0

    def snapshot(self) -> FrameSnapshot:
        return FrameSnapshot(
            animation=self.current_animation,
            frame_index=self.frame_index,
            position=(self.position[0], self.position[1]),
        )

    def set_state(self, animation: str) -> None:
        self.current_animation = animation
        self.state_elapsed_ms = 0
        self.frame_elapsed_ms = 0
        self.frame_index = 0
        self.looping = animation != "click_reactions"

    def trigger_click_reaction(self) -> None:
        self.set_state("click_reactions")

    def _duration_for(self, animation: str) -> int:
        if animation.startswith("walk_"):
            return self.walk_duration_ms
        if animation == "sleep":
            return self.sleep_duration_ms
        return self.idle_duration_ms

    def _pick_next_idle_family(self) -> str:
        roll = self.random.random()
        if roll < 0.45:
            return "idle"
        if roll < 0.8:
            return "walk_left" if self.random.random() < 0.5 else "walk_right"
        return "sleep"

    def _move_if_needed(self, elapsed_ms: int, screen_width: int) -> None:
        if self.current_animation == "walk_left":
            self.position[0] = max(0, self.position[0] - self.walk_speed_px)
            if self.position[0] <= 0:
                self.set_state("idle")
        elif self.current_animation == "walk_right":
            max_x = max(0, screen_width - self.footprint_size[0])
            self.position[0] = min(max_x, self.position[0] + self.walk_speed_px)
            if self.position[0] >= max_x:
                self.set_state("idle")

    def advance(self, elapsed_ms: int, *, screen_width: int) -> FrameSnapshot:
        self.state_elapsed_ms += elapsed_ms
        self.frame_elapsed_ms += elapsed_ms
        frame_count = len(self.manifest.animations[self.current_animation].frames)

        while self.frame_elapsed_ms >= self.frame_interval_ms:
            self.frame_elapsed_ms -= self.frame_interval_ms
            self.frame_index += 1
            if self.looping:
                self.frame_index %= frame_count
            elif self.frame_index >= frame_count:
                self.set_state("idle")
                frame_count = len(self.manifest.animations[self.current_animation].frames)
                break

        self._move_if_needed(elapsed_ms, screen_width)

        if self.current_animation != "click_reactions" and self.state_elapsed_ms >= self._duration_for(self.current_animation):
            self.set_state(self._pick_next_idle_family())

        return self.snapshot()
