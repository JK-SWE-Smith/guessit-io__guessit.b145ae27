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


def date(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    return Rebulk().rebulk(
        # Year pattern (4 digits)
        dict(name='year',
             pattern=build_or_pattern([r'\d{4}']),
             validator=valid_year,
             validators=seps_surround),
        # Week pattern (like 2023W01 or 2023-W01)
        dict(name='week',
             pattern=build_or_pattern([r'\d{4}W\d{2}', r'\d{4}-W\d{2}']),
             validator=valid_week,
             validators=seps_surround),
        # Full date pattern
        dict(name='date',
             pattern=search_date,
             validators=seps_surround)
    )


class KeepMarkedYearInFilepart(Rule):
    """
    Keep first years marked with [](){} in filepart, or if no year is marked, ensure it won't override titles.
    """
    priority = 64
    consequence = RemoveMatch

    def enabled(self, context):
        return not is_disabled(context, 'year')

    def when(self, matches, context):
        ret = []
        if len(matches.named('year')) > 1:
            for filepart in matches.markers.named('path'):
                years = matches.range(filepart.start, filepart.end, lambda match: match.name == 'year')
                if len(years) > 1:
                    group_years = []
                    ungroup_years = []
                    for year in years:
                        if matches.markers.at_match(year, lambda marker: marker.name == 'group'):
                            group_years.append(year)
                        else:
                            ungroup_years.append(year)
                    if group_years and ungroup_years:
                        ret.extend(ungroup_years)
                        ret.extend(group_years[1:])  # Keep the first year in marker.
                    elif not group_years:
                        ret.append(ungroup_years[0])  # Keep first year for title.
                        if len(ungroup_years) > 2:
                            ret.extend(ungroup_years[2:])
        return ret
