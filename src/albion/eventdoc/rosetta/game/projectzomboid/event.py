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

from albion.eventdoc.rosetta.object import RosettaObject
from ...lua.callback import LuaCallback
from .context import ZomboidContext


class ZomboidEvent(RosettaObject):
    def __init__(self, name: str):
        super().__init__(name)
        self.deprecated: bool = False
        self.callback: LuaCallback | None = None
        self.context: ZomboidContext = ZomboidContext()
        self.tags: list[str] = []
