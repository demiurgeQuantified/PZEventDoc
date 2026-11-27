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

class EventInvocation:
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.arguments: list[str] = []


class Event:
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.arguments: list[list[str]] = []


def merge_results(a: list[Event], b: list[Event]) -> list[Event]:
    event_dict = {event.name: event for event in a}
    for event in b:
        if event_dict.get(event.name) is None:
            event_dict[event.name] = event
        else:
            event_dict[event.name].arguments += event.arguments

    return list(event_dict.values())
