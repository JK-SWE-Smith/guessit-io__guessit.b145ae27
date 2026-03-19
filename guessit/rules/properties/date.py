#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
date, week and year properties
"""
import re

from rebulk import Rebulk, RemoveMatch, Rule

from ..common import dash
from ..common.date import search_date, valid_year, valid_week
from ..common.pattern import is_disabled
from ..common.validators import seps_surround
from ...reutils import build_or_pattern


def date(config):  # pylint:disable=unused-argument
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk().defaults(validator=seps_surround)

    rebulk.regex(r"\d{4}", name="year", formatter=int,
                 disabled=lambda context: is_disabled(context, 'year'),
                 conflict_solver=lambda match, other: other
                 if other.name in ('episode', 'season') and len(other.raw) < len(match.raw)
                 else '__default__',
                 validator=lambda match: seps_surround(match) and valid_year(match.value))

    rebulk.regex(build_or_pattern(config.get('week_words')) + r"-?(\d{1,2})",
                 name="week", formatter=int,
                 children=True,
                 flags=re.IGNORECASE, abbreviations=[dash],
                 conflict_solver=lambda match, other: other
                 if other.name in ('episode', 'season') and len(other.raw) < len(match.raw)
                 else '__default__',
                 validator=lambda match: seps_surround(match) and valid_week(match.value))

    def date_functional(string, context):  # pylint:disable=inconsistent-return-statements
        """
        Search for date in the string and retrieves match

        :param string:
        :return:
        """

        ret = search_date(string, context.get('date_year_first'), context.get('date_day_first'))
        if ret:
            return ret[0], ret[1], {'value': ret[2]}

    rebulk.functional(date_functional, name="date", properties={'date': [None]},
                      disabled=lambda context: is_disabled(context, 'date'),
                      conflict_solver=lambda match, other: other
                      if other.name in ('episode', 'season', 'crc32')
                      else '__default__')

    rebulk.rules(KeepMarkedYearInFilepart)

    return rebulk


class KeepMarkedYearInFilepart(Rule):
    """
    Keep first years marked with [](){} in filepart, or if no year is marked, ensure it won't override titles.
    """
    priority = 64
    consequence = RemoveMatch

    def enabled(self, context):
        return not is_disabled(context, 'year')

    def when(self, matches, context):
        """
        Keep first years marked with [](){} in filepart, or if no year is marked, ensure it won't override titles.
        """
        # Get all year matches
        year_matches = matches.named('year')
    
        if not year_matches:
            return []
    
        # Check for marked years (enclosed in brackets)
        marked_years = []
        for year_match in year_matches:
            # Check if the year is surrounded by [], (), or {}
            raw = year_match.raw
            if ((raw.startswith('[') and raw.endswith(']')) or
                    (raw.startswith('(') and raw.endswith(')')) or
                    (raw.startswith('{') and raw.endswith('}'))):
                marked_years.append(year_match)
    
        # If there are marked years, keep only the first one, remove others
        if marked_years:
            if len(marked_years) > 1:
                return marked_years[1:]
            return []
    
        # If no marked years, remove years that are in filepart (would override titles)
        # This typically means years that are not properly separated from the rest
        to_remove = []
        for year_match in year_matches:
            # Check if year is in filepart and might override title
            # A year overrides title if it's not properly surrounded by separators
            if year_match.span:
                # Get the raw string before and after the year
                start, end = year_match.span
                # If the year is at the beginning or not properly separated, it might override title
                if start == 0 or (start > 0 and year_match.raw.startswith(str(year_match.value))):
                    to_remove.append(year_match)
    
        return to_remove
