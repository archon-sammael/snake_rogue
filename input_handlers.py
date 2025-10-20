"""
Input handlers module for the roguelike game.
"""

from __future__ import annotations

import tcod

from actions import Action, BumpAction, EscapeAction


class EventHandler(tcod.event.EventDispatch[Action]):
    """Handle events and dispatch actions."""
    
    def ev_quit(self, event: tcod.event.Quit) -> Action | None:
        """Handle quit event."""
        raise SystemExit()
    
    def ev_keydown(self, event: tcod.event.KeyDown) -> Action | None:
        """Handle keydown events."""
        action: Action | None = None
        
        key = event.sym
        
        if key == tcod.event.KeySym.UP or key == tcod.event.KeySym.KP_8:
            action = BumpAction(dx=0, dy=-1)
        elif key == tcod.event.KeySym.DOWN or key == tcod.event.KeySym.KP_2:
            action = BumpAction(dx=0, dy=1)
        elif key == tcod.event.KeySym.LEFT or key == tcod.event.KeySym.KP_4:
            action = BumpAction(dx=-1, dy=0)
        elif key == tcod.event.KeySym.RIGHT or key == tcod.event.KeySym.KP_6:
            action = BumpAction(dx=1, dy=0)
        elif key == tcod.event.KeySym.KP_7:
            action = BumpAction(dx=-1, dy=-1)
        elif key == tcod.event.KeySym.KP_9:
            action = BumpAction(dx=1, dy=-1)
        elif key == tcod.event.KeySym.KP_1:
            action = BumpAction(dx=-1, dy=1)
        elif key == tcod.event.KeySym.KP_3:
            action = BumpAction(dx=1, dy=1)
        elif key == tcod.event.KeySym.KP_5:
            action = BumpAction(dx=0, dy=0)
        
        # WASD keys
        elif key == tcod.event.KeySym.W:
            action = BumpAction(dx=0, dy=-1)
        elif key == tcod.event.KeySym.S:
            action = BumpAction(dx=0, dy=1)
        elif key == tcod.event.KeySym.A:
            action = BumpAction(dx=-1, dy=0)
        elif key == tcod.event.KeySym.D:
            action = BumpAction(dx=1, dy=0)
        
        # Escape key
        elif key == tcod.event.KeySym.ESCAPE:
            action = EscapeAction()
        
        # No valid key was pressed
        return action
