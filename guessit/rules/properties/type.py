#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
type property
"""
from rebulk import CustomRule, Rebulk, POST_PROCESS
from rebulk.match import Match

from ..common.pattern import is_disabled
from ...rules.processors import Processors


def _type(matches, value):
    """
    Define type match with given value.
    :param matches:
    :param value:
    :return:
    """
    matches.append(Match(len(matches.input_string), len(matches.input_string), name='type', value=value))


def type_(config):  # pylint:disable=unused-argument
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk(disabled=lambda context: is_disabled(context, 'type'))
    rebulk = rebulk.rules(TypeProcessor)

    return rebulk


class TypeProcessor(CustomRule):
    """
    Post processor to find file type based on all others found matches.
    """
    priority = POST_PROCESS
    dependency = Processors
    properties = {'type': ['episode', 'movie']}

    def when(self, matches, context):
        """Check if type should be added based on other matches."""
        # If type is already defined, don't add it
        if matches.named('type'):
            return None

        # Check if there are episode or movie matches
        if matches.named('episode'):
            return 'episode'
        elif matches.named('movie'):
            return 'movie'

        return None

    def then(self, matches, when_response, context):
        """Add the type match based on when response."""
        if when_response:
            _type(matches, when_response)
