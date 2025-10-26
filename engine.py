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
    
    def handle_events(self, events: tcod.event.Event | list[tcod.event.Event]) -> None:
        """Handle game events."""
        # Convert single event to list for consistency
        if isinstance(events, tcod.event.Event):
            events_list = [events]
        else:
            events_list = events
            
        for event in events_list:
            action = self.event_handler.dispatch(event)
            
            if action is None:
                continue
                
            action.perform(self, self.player)
    
    def handle_enemy_turns(self) -> None:
        """Handle AI turns for all entities with AI."""
        for entity in self.entities:
            if entity.ai and entity is not self.player:
                action = entity.ai.get_action(self)
                if action is not None:
                    action.perform(self, entity)
    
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
