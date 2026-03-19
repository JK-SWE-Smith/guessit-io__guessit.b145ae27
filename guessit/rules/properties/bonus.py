#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
bonus property
"""
from rebulk import Rebulk, AppendMatch, Rule
from rebulk.remodule import re

from .title import TitleFromPosition
from ..common.formatters import cleanup
from ..common.pattern import is_disabled
from ...config import load_config_patterns


def bonus(config):  # pylint:disable=unused-argument
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk(disabled=lambda context: is_disabled(context, 'bonus'))
    rebulk = rebulk.regex_defaults(name='bonus', flags=re.IGNORECASE)

    load_config_patterns(rebulk, config.get('bonus'))

    rebulk.rules(BonusTitleRule)

    return rebulk


class BonusTitleRule(Rule):
    """
    Find bonus title after bonus.
    """
    dependency = TitleFromPosition
    consequence = AppendMatch
    properties = {'bonus_title': [None]}

    def when(self, matches, context):
        """Find bonus title after bonus."""
        # Get all bonus matches
        bonus_matches = matches.named('bonus')
        
        # If no bonus matches, return None
        if not bonus_matches:
            return None
        
        # Get all title matches
        title_matches = matches.named('title')
        
        # If no title matches, return None
        if not title_matches:
            return None
        
        # Find titles that come after the bonus
        result = []
        for bonus in bonus_matches:
            for title in title_matches:
                # Check if title comes after bonus
                if title.start > bonus.end:
                    result.append(title)
        
        return result if result else None
