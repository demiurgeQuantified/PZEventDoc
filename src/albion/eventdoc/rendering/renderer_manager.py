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

from __future__ import annotations

from typing import Type, TYPE_CHECKING
if TYPE_CHECKING:
    from albion.eventdoc.rendering.renderers.base_renderer import BaseRenderer


renderers: dict[str, Type[BaseRenderer]] = {}


def get_renderer_class(name: str) -> Type[BaseRenderer] | None:
    return renderers.get(name)


def get_renderer(name: str) -> BaseRenderer | None:
    renderer_class = get_renderer_class(name)
    if renderer_class is None:
        return None

    return renderer_class(name)


def register_renderer(generator_class: Type[BaseRenderer], names: list[str]):
    """
    Registers a class as the generator for a file extension

    :param generator_class: The class to handle these extensions with
    :param names: List of names to register this generator under
    :return:
    """
    for name in names:
        renderers[name] = generator_class
