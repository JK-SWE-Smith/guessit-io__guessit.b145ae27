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
    rebulk.defaults(name="group", marker=True)

    starting = config['starting']
    ending = config['ending']

    if len(starting) != len(ending):
        raise ConfigurationException("Starting and ending groups must have the same length")

    def mark_groups(input_string):
        """
        Functional pattern to mark groups (...), [...] and {...}.

        :param input_string:
        :return:
        """
        import re
        from rebulk.match import Match
    
        matches = []
        # Pattern to match any of the three group types: (...), [...], and {...}
        pattern = r'[\(\[\{][^\)\]\}]*[\)\]\}]'
    
        for match in re.finditer(pattern, input_string):
            matches.append(Match(match.start(), match.end(), input_string, name="group", marker=True))
    
        return matches

    rebulk.functional(mark_groups)
    return rebulk
