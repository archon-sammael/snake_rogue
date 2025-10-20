"""
Game engine module for the roguelike game.
"""

from __future__ import annotations

import tcod

from components import Entity
from game_map import GameMap
from input_handlers import EventHandler


class Engine:
    """Main game engine class."""
    
    def __init__(
        self,
        entities: set[Entity],
        event_handler: EventHandler,
        game_map: GameMap,
        player: Entity,
    ):
        """Initialize the game engine."""
        self.entities = entities
        self.event_handler = event_handler
        self.game_map = game_map
        self.player = player
    
    def handle_events(self, events: list[tcod.event.Event]) -> None:
        """Handle game events."""
        for event in events:
            action = self.event_handler.dispatch(event)
            
            if action is None:
                continue
                
            action.perform(self, self.player)
    
    def render(self, console: tcod.Console, context: tcod.context.Context) -> None:
        """Render the game."""
        # Clear the console
        console.clear()
        
        # Render the game map
        self.game_map.render(console)
        
        # Render entities
        for entity in self.entities:
            console.print(entity.x, entity.y, entity.char, fg=entity.color)
        
        # Present the console
        context.present(console)
