#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
container property
"""
from rebulk.remodule import re

from rebulk import Rebulk

from ..common import seps
from ..common.pattern import is_disabled
from ..common.validators import seps_surround
from ...reutils import build_or_pattern


def container(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    container_formats = ['mkv', 'mp4', 'avi', 'mov', 'wmv', 'flv', 'webm', 'm4v', 'mpeg', 'mpg', 'm2v', 'ts',
                         'm2ts', 'vob', 'ogm', 'ogv', '3gp', '3g2', 'f4v', 'swf', 'iso']

    return Rebulk().regex_defaults(flags=re.IGNORECASE) \
        .default_properties(name='container',
                            properties={'container': [{0: None}]}) \
        .regex_patterns(build_or_pattern(container_formats, name='container',
                                         boundary=seps.surround,
                                         remove_seps=True))
