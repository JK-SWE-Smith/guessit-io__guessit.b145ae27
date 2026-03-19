#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
size property
"""
from rebulk.remodule import re

from rebulk import Rebulk

from ..common import dash
from ..common.quantity import Size
from ..common.pattern import is_disabled
from ..common.validators import seps_surround


def size(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    bulk = Rebulk().regex_defaults(flags=re.IGNORECASE)

    bulk.defaults(name="size",
                  validator=seps_surround,
                  disabled=is_disabled(config, "size"))

    bulk.regex(r"\d+[\.,]\d+|\d+",
               r"\s*".join([r"(?:(?:[0-9]+[\.,][0-9]+|[0-9]+)",
                           r"(?:(?:" + r"|".join([r"b(?:ytes?)?",
                                                  r"k(?:b(?:ytes?)?)?",
                                                  r"m(?:b(?:ytes?)?)?",
                                                  r"g(?:b(?:ytes?)?)?",
                                                  r"t(?:b(?:ytes?)?)?",
                                                  r"p(?:b(?:ytes?)?)?"]) + r")))"]),
               children=True,
               validator=seps_surround,
               value=Size,
               private=True,
               dash=dash)

    bulk.regex(r"\d+[\.,]\d+|\d+",
               r"\s*".join([r"(?:(?:[0-9]+[\.,][0-9]+|[0-9]+)",
                           r"(?:(?:" + r"|".join([r"b(?:ytes?)?",
                                                  r"k(?:b(?:ytes?)?)?",
                                                  r"m(?:b(?:ytes?)?)?",
                                                  r"g(?:b(?:ytes?)?)?",
                                                  r"t(?:b(?:ytes?)?)?",
                                                  r"p(?:b(?:ytes?)?)?"]) + r")))"]),
               children=True,
               validator=seps_surround,
               value=Size,
               dash=dash)

    return bulk
