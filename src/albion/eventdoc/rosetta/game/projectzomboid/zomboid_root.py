"""
    Copyright (C) 2026 albion

    This program is free software: you can redistribute it and/or modify
    it under the terms of version 3 of the GNU General Public License as
    published by the Free Software Foundation.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from albion.eventdoc.rosetta.game.projectzomboid.event import ZomboidEvent
from albion.eventdoc.rosetta.lua.callback import LuaCallback


class ZomboidRoot:
    def __init__(self):
        self.events: list[ZomboidEvent] = []
        self.hooks: list[ZomboidEvent] = []
        self.callbacks: dict[str, LuaCallback] = {}
