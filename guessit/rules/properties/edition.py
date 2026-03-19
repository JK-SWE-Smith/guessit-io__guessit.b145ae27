#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
edition property
"""
from rebulk import Rebulk
from rebulk.remodule import re

from ..common import dash
from ..common.pattern import is_disabled
from ..common.validators import seps_surround
from ...config import load_config_patterns


def edition(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk().defaults(cleaned=True, remove_default=True)

    if is_disabled(config, 'edition'):
        return rebulk

    patterns = load_config_patterns(config)

    rebulk.pattern(
        r'director\'?s? cut',
        validator=seps_surround,
        name='edition',
        value='Director\'s Cut',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'extended( edition)?',
        validator=seps_surround,
        name='edition',
        value='Extended Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'uncut',
        validator=seps_surround,
        name='edition',
        value='Uncut',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'final cut',
        validator=seps_surround,
        name='edition',
        value='Final Cut',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'special( edition)?',
        validator=seps_surround,
        name='edition',
        value='Special Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'anniversary( edition)?',
        validator=seps_surround,
        name='edition',
        value='Anniversary Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'remastered( edition)?',
        validator=seps_surround,
        name='edition',
        value='Remastered',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'collector\'?s? edition',
        validator=seps_surround,
        name='edition',
        value='Collector\'s Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'limited( edition)?',
        validator=seps_surround,
        name='edition',
        value='Limited Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'ultimate( edition)?',
        validator=seps_surround,
        name='edition',
        value='Ultimate Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'criterion( collection)?',
        validator=seps_surround,
        name='edition',
        value='Criterion Collection',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'unrated',
        validator=seps_surround,
        name='edition',
        value='Unrated',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'theatrical( version)?',
        validator=seps_surround,
        name='edition',
        value='Theatrical',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'international( version)?',
        validator=seps_surround,
        name='edition',
        value='International',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'original( cut)?',
        validator=seps_surround,
        name='edition',
        value='Original Cut',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'regional( version)?',
        validator=seps_surround,
        name='edition',
        value='Regional',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'gold( edition)?',
        validator=seps_surround,
        name='edition',
        value='Gold Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'classic( edition)?',
        validator=seps_surround,
        name='edition',
        value='Classic Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'deluxe( edition)?',
        validator=seps_surround,
        name='edition',
        value='Deluxe Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'platinum( edition)?',
        validator=seps_surround,
        name='edition',
        value='Platinum Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'diamond( edition)?',
        validator=seps_surround,
        name='edition',
        value='Diamond Edition',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'authorized( edition)?',
        validator=seps_surround,
        name='edition',
        value='Authorized',
        flags=re.IGNORECASE
    )

    rebulk.pattern(
        r'uncut',
        validator=seps_surround,
        name='edition',
        value='Uncut',
        flags=re.IGNORECASE
    )

    return rebulk
