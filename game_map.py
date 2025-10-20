"""
Game map module for the roguelike game.
"""

from __future__ import annotations

import tcod

import random


class Tile:
    """A tile on the game map."""
    
    def __init__(self, blocked: bool, block_sight: bool = None):
        """Initialize the tile."""
        self.blocked = blocked
        
        # If a tile is blocked, it also blocks sight
        if block_sight is None:
            block_sight = blocked
            
        self.block_sight = block_sight


class GameMap:
    """The game map."""
    
    def __init__(self, width: int, height: int):
        """Initialize the game map."""
        self.width = width
        self.height = height
        self.tiles = self.initialize_tiles()
    
    def initialize_tiles(self) -> list[list[Tile]]:
        """Initialize the tiles."""
        return [[Tile(True) for y in range(self.height)] for x in range(self.width)]
    
    def in_bounds(self, x: int, y: int) -> bool:
        """Check if coordinates are within the map bounds."""
        return 0 <= x < self.width and 0 <= y < self.height
    
    def is_blocked(self, x: int, y: int) -> bool:
        """Check if a tile is blocked."""
        if not self.in_bounds(x, y):
            return True
        return self.tiles[x][y].blocked
    
    def render(self, console: tcod.Console) -> None:
        """Render the game map."""
        for x in range(self.width):
            for y in range(self.height):
                if self.tiles[x][y].block_sight:
                    console.tiles_rgb[x, y] = ord("#"), (64, 64, 64), (0, 0, 0)
                else:
                    console.tiles_rgb[x, y] = ord("."), (128, 128, 128), (0, 0, 0)
    
    def create_room(self, room: Rect) -> None:
        """Create a room on the map."""
        for x in range(room.x1 + 1, room.x2):
            for y in range(room.y1 + 1, room.y2):
                self.tiles[x][y] = Tile(False)
    
    def create_h_tunnel(self, x1: int, x2: int, y: int) -> None:
        """Create a horizontal tunnel."""
        for x in range(min(x1, x2), max(x1, x2) + 1):
            self.tiles[x][y] = Tile(False)
    
    def create_v_tunnel(self, y1: int, y2: int, x: int) -> None:
        """Create a vertical tunnel."""
        for y in range(min(y1, y2), max(y1, y2) + 1):
            self.tiles[x][y] = Tile(False)
    
    def generate(self) -> None:
        """Generate a simple dungeon."""
        # Create some rooms
        rooms = []
        num_rooms = 0
        
        for r in range(20):  # Maximum number of rooms
            # Random width and height
            w = random.randint(6, 12)
            h = random.randint(6, 12)
            # Random position without going out of the boundaries of the map
            x = random.randint(0, self.width - w - 1)
            y = random.randint(0, self.height - h - 1)
            
            # "Rect" class makes rectangles easier to work with
            new_room = Rect(x, y, w, h)
            
            # Run through the other rooms and see if they intersect with this one
            for other_room in rooms:
                if new_room.intersect(other_room):
                    break
            else:
                # This means there are no intersections, so this room is valid
                # "Paint" it to the map's tiles
                self.create_room(new_room)
                
                # Center coordinates of new room, will be useful later
                (new_x, new_y) = new_room.center()
                
                if num_rooms == 0:
                    # This is the first room, where the player starts at
                    pass  # player.x, player.y = new_x, new_y
                else:
                    # All rooms after the first:
                    # Connect it to the previous room with a tunnel
                    # Center coordinates of previous room
                    (prev_x, prev_y) = rooms[num_rooms - 1].center()
                    
                    # Flip a coin (random number that is either 0 or 1)
                    if random.randint(0, 1) == 1:
                        # First move horizontally, then vertically
                        self.create_h_tunnel(prev_x, new_x, prev_y)
                        self.create_v_tunnel(prev_y, new_y, new_x)
                    else:
                        # First move vertically, then horizontally
                        self.create_v_tunnel(prev_y, new_y, prev_x)
                        self.create_h_tunnel(prev_x, new_x, new_y)
                
                # Finally, append the new room to the list
                rooms.append(new_room)
                num_rooms += 1


class Rect:
    """A rectangle on the map."""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        """Initialize the rectangle."""
        self.x1 = x
        self.y1 = y
        self.x2 = x + width
        self.y2 = y + height
    
    def center(self) -> tuple[int, int]:
        """Get the center point of the rectangle."""
        center_x = int((self.x1 + self.x2) / 2)
        center_y = int((self.y1 + self.y2) / 2)
        return center_x, center_y
    
    def intersect(self, other: Rect) -> bool:
        """Check if this rectangle intersects with another."""
        return (
            self.x1 <= other.x2
            and self.x2 >= other.x1
            and self.y1 <= other.y2
            and self.y2 >= other.y1
        )
