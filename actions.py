"""
Actions module for the roguelike game.
"""

from __future__ import annotations

import random
from typing import TYPE_CHECKING
import tcod

from components import Entity
from game_map import GameMap

if TYPE_CHECKING:
    from engine import Engine


class Action:
    """Base class for all actions."""

    def perform(self, engine: Engine, entity: Entity) -> None:
        """Perform this action with the objects needed to determine its scope."""
        raise NotImplementedError()


class AI:
    """Base AI class."""

    def __init__(self, entity: Entity):
        """Initialize the AI."""
        self.entity = entity

    def get_action(self, engine: Engine) -> Action | None:
        """Get the action the AI wants to take."""
        raise NotImplementedError()


class HostileEnemy(AI):
    """AI for hostile enemies that move towards the player."""

    def get_action(self, engine: Engine) -> Action | None:
        """Get the action for an enemy - always move towards the player."""
        # Calculate direction toward the player
        dx = engine.player.x - self.entity.x
        dy = engine.player.y - self.entity.y

        # Normalize the direction to -1, 0, or 1 for each axis
        # This ensures the enemy moves one step at a time toward the player
        if dx != 0:
            dx = 1 if dx > 0 else -1
        if dy != 0:
            dy = 1 if dy > 0 else -1

        return BumpAction(dx, dy)


class EscapeAction(Action):
    """Action to exit the game."""

    def perform(self, engine: Engine, entity: Entity) -> None:
        """Exit the game."""
        raise SystemExit()


class MovementAction(Action):
    """Action to move an entity."""

    def __init__(self, dx: int, dy: int):
        """Initialize the movement action."""
        super().__init__()
        self.dx = dx
        self.dy = dy

    def perform(self, engine: Engine, entity: Entity) -> None:
        """Perform the movement."""
        dest_x = entity.x + self.dx
        dest_y = entity.y + self.dy

        if not engine.game_map.in_bounds(dest_x, dest_y):
            return  # Destination is out of bounds.

        if engine.game_map.is_blocked(dest_x, dest_y):
            return  # Destination is blocked by a tile.

        entity.move(self.dx, self.dy)


class BumpAction(Action):
    """Action to bump into something (attempt to move or attack)."""

    def __init__(self, dx: int, dy: int):
        """Initialize the bump action."""
        super().__init__()
        self.dx = dx
        self.dy = dy

    def perform(self, engine: Engine, entity: Entity) -> None:
        """Perform the bump action."""
        dest_x = entity.x + self.dx
        dest_y = entity.y + self.dy

        if not engine.game_map.in_bounds(dest_x, dest_y):
            return  # Destination is out of bounds.

        if engine.game_map.is_blocked(dest_x, dest_y):
            return  # Destination is blocked by a tile.

        # Check for entities at the destination
        for target in engine.entities:
            if target.x == dest_x and target.y == dest_y:
                # TODO: Implement attack logic here
                print(f"You bump into the {target.char}!")
                return

        # No entity blocking, so move
        entity.move(self.dx, self.dy)
