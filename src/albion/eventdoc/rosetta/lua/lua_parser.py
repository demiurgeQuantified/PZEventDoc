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

from albion.eventdoc.rosetta.lua.callback import LuaCallback
from albion.eventdoc.rosetta.lua.parameter import LuaParameter
from albion.eventdoc.rosetta.lua.return_value import LuaReturn


def parse_parameter(json: dict) -> LuaParameter:
    parameter = LuaParameter(json["name"])
    parameter.notes = json.get("notes", "")

    parameter.type = json["type"]
    parameter.optional = json.get("optional", False)
    parameter.nullable = json.get("nullable", False)

    return parameter


def parse_return(json: dict) -> LuaReturn:
    retval = LuaReturn(json.get("name", ""))
    retval.notes = json.get("notes", "")

    retval.type = json["type"]
    retval.nullable = json.get("nullable", False)

    return retval


def parse_callback(json: dict) -> LuaCallback:
    callback = LuaCallback(json.get("name", ""))
    callback.notes = json.get("notes", "")
    callback.tags = json.get("tags", callback.tags)

    for parameter in json["parameters"]:
        callback.parameters.append(parse_parameter(parameter))
    if (returns := json.get("return")) is not None:
        for retval in returns:
            callback.returns.append(parse_return(retval))

    return callback
