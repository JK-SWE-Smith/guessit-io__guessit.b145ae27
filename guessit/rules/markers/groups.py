#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Groups markers (...), [...] and {...}
"""
from rebulk import Rebulk

from ...options import ConfigurationException

def groups(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk()
    
    # Group parentheses (...)
    rebulk.pattern(r'\([^)]*\)', group='()', children=True)
    
    # Group square brackets [...]
    rebulk.pattern(r'\[[^\]]*\]', group='[]', children=True)
    
    # Group curly braces {...}
    rebulk.pattern(r'\{[^}]*\}', group='{}', children=True)
    
    return rebulk
