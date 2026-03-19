#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Website property.
"""
try:
    from importlib.resources import files  # @UnresolvedImport
except ImportError:
    from importlib_resources import files  # @UnresolvedImport

from rebulk.remodule import re

from rebulk import Rebulk, Rule, RemoveMatch
from ..common import seps
from ..common.formatters import cleanup
from ..common.pattern import is_disabled
from ..common.validators import seps_surround
from ...reutils import build_or_pattern


def website(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    bulk = Rebulk().regex_defaults(flags=re.IGNORECASE, abbreviations=seps)
    bulk = bulk.regex(
        r'(?:https?://)?(?:www\.|ww\.)?(?P<website_prefix>www\.|ww\.)?(?P<website>[a-z0-9]+(?:\.[a-z0-9]+)+)',
        validator=seps_surround,
        validator_kwargs={'require_seps': False},
        tags=['website.prefix'],
        name='website',
        children=True,
        private_parent=True,
    )
    bulk = bulk.regex(
        r'(?P<website>[][a-z0-9]+(?:\.[a-z0-9]+)+)',
        validator=seps_surround,
        validator_kwargs={'require_seps': False},
        tags=['website.prefix'],
        name='website',
        children=True,
        private_parent=True,
    )

    return bulk


class ValidateWebsitePrefix(Rule):
    """
    Validate website prefixes
    """
    priority = 64
    consequence = RemoveMatch

    def when(self, matches, context):
        to_remove = []
        for prefix in matches.tagged('website.prefix'):
            website_match = matches.next(prefix, predicate=lambda match: match.name == 'website', index=0)
            if (not website_match or
                    matches.holes(prefix.end, website_match.start,
                                  formatter=cleanup, seps=seps, predicate=lambda match: match.value)):
                to_remove.append(prefix)
        return to_remove
