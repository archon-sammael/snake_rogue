#!/usr/bin/env python3
"""
Sample tcod Roguelike Game

A simple roguelike game built with libtcod.
Use WASD or arrow keys to move around.
You'll encounter an enemy (red 'E') that chases you every turn!
Press ESC or close the window to quit.
"""

import tcod
from engine import Engine
from components import Entity
from input_handlers import EventHandler
from game_map import GameMap
from actions import HostileEnemy


def main() -> None:
    """Main entry point for the game."""
    # Set up the console
    screen_width = 80
    screen_height = 50

    # Load the default tileset
    tileset = tcod.tileset.load_tilesheet(
        "data/Alloy_curses_12x12.png",
        columns=16,
        rows=16,
        charmap=tcod.tileset.CHARMAP_CP437,
    )

    # Create the main console
    console = tcod.Console(screen_width, screen_height, order="F")

    # Create the game map
    map_width = 80
    map_height = 45

    # Create game map first
    game_map = GameMap(map_width, map_height)
    game_map.generate()

    # Create player
    player = Entity(int(screen_width / 2), int(screen_height / 2), "@", (255, 255, 255))

    # Create enemy with AI
    enemy = Entity(
        int(screen_width / 2 - 5),
        int(screen_height / 2),
        "E",
        (255, 0, 0),
        ai_cls=HostileEnemy,
    )

    # Create entities list
    entities = {enemy, player}

    # Create event handler
    event_handler = EventHandler()

    # Create engine
    engine = Engine(
        entities=entities,
        event_handler=event_handler,
        game_map=game_map,
        player=player,
    )

    # Main game loop
    with tcod.context.new_terminal(
        screen_width,
        screen_height,
        tileset=tileset,
        title="Python Roguelike",
        vsync=True,
    ) as context:
        while True:
            # Render the game
            engine.render(console=console, context=context)

            # Handle events
            events = tcod.event.wait()

            # Process events
            engine.handle_events(events)

            # Handle enemy AI turns
            engine.handle_enemy_turns()


if __name__ == "__main__":
    main()
