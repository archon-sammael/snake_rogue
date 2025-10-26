"""
Components module for the roguelike game.
"""

from __future__ import annotations

import random


class Entity:
    """A generic object to represent players, enemies, items, etc."""
    
    def __init__(self, x: int, y: int, char: str, color: tuple[int, int, int], ai_cls=None):
        """Initialize the entity."""
        self.x = x
        self.y = y
        self.char = char
        self.color = color
        
        # Create AI instance if provided
        if ai_cls is not None:
            self.ai = ai_cls(self)
        else:
            self.ai = None
    
    def move(self, dx: int, dy: int) -> None:
        """Move the entity by a given amount."""
        self.x += dx
        self.y += dy
