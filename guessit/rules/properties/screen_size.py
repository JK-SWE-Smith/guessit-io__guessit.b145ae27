#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
screen_size property
"""
from rebulk.match import Match
from rebulk.remodule import re

from rebulk import Rebulk, Rule, RemoveMatch, AppendMatch

from ..common.pattern import is_disabled
from ..common.quantity import FrameRate
from ..common.validators import seps_surround
from ..common import dash, seps
from ...reutils import build_or_pattern


def screen_size(config):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    standard_heights = config.get('standard_heights', [240, 480, 720, 1080, 1440, 2160, 4320])
    min_ar = config.get('min_ar', 1.3)
    max_ar = config.get('max_ar', 1.9)

    scan_types = 'i|p'
    frame_rate_prefix = config.get('frame_rate_prefix', '@')

    res_pattern = build_or_pattern(standard_heights)
    res_pattern = res_pattern + '(?:' + scan_types + ')?(?:' + frame_rate_prefix + r'\d+(?:\.\d+)?)?'

    return Rebulk().default(
        name='screen_size',
        children=[
            {'name': 'height', 'type': int},
            {'name': 'width', 'type': int},
            {'name': 'scan_type'},
            {'name': 'frame_rate'}
        ],
        rules=[
            PostProcessScreenSize(standard_heights, min_ar, max_ar),
            ScreenSizeOnlyOne(),
            ResolveScreenSizeConflicts()
        ]
    ).string(
        pattern=res_pattern,
        name='screen_size',
        validator=seps_surround,
        children=[
            {'name': 'height', 'type': int, 'formatter': int, 'group': 0},
            {'name': 'scan_type', 'optional': True, 'group': 0},
            {'name': 'frame_rate', 'optional': True, 'group': 0,
             'formatter': FrameRate.fromstring}
        ]
    ).string(
        pattern=r'\d+x\d+',
        name='screen_size',
        validator=seps_surround,
        children=[
            {'name': 'width', 'type': int, 'group': 0},
            {'name': 'height', 'type': int, 'group': 0},
            {'name': 'scan_type', 'optional': True, 'group': 0}
        ]
    )


class PostProcessScreenSize(Rule):
    """
    Process the screen size calculating the aspect ratio if available.

    Convert to a standard notation (720p, 1080p, etc) when it's a standard resolution and
    aspect ratio is valid or not available.

    It also creates an aspect_ratio match when available.
    """
    consequence = AppendMatch

    def __init__(self, standard_heights, min_ar, max_ar):
        super().__init__()
        self.standard_heights = standard_heights
        self.min_ar = min_ar
        self.max_ar = max_ar

    def when(self, matches, context):
        to_append = []
        for match in matches.named('screen_size'):
            if not is_disabled(context, 'frame_rate'):
                for frame_rate in match.children.named('frame_rate'):
                    frame_rate.formatter = FrameRate.fromstring
                    to_append.append(frame_rate)

            values = match.children.to_dict()
            if 'height' not in values:
                continue

            scan_type = (values.get('scan_type') or 'p').lower()
            height = values['height']
            if 'width' not in values:
                match.value = f'{height}{scan_type}'
                continue

            width = values['width']
            calculated_ar = float(width) / float(height)

            aspect_ratio = Match(match.start, match.end, input_string=match.input_string,
                                 name='aspect_ratio', value=round(calculated_ar, 3))

            if not is_disabled(context, 'aspect_ratio'):
                to_append.append(aspect_ratio)

            if height in self.standard_heights and self.min_ar < calculated_ar < self.max_ar:
                match.value = f'{height}{scan_type}'
            else:
                match.value = f'{width}x{height}'

        return to_append


class ScreenSizeOnlyOne(Rule):
    """
    Keep a single screen_size per filepath part.
    """
    consequence = RemoveMatch

    def when(self, matches, context):
        to_remove = []
        for filepart in matches.markers.named('path'):
            screensize = list(reversed(matches.range(filepart.start, filepart.end,
                                                     lambda match: match.name == 'screen_size')))
            if len(screensize) > 1 and len(set((match.value for match in screensize))) > 1:
                to_remove.extend(screensize[1:])

        return to_remove


class ResolveScreenSizeConflicts(Rule):
    """
    Resolve screen_size conflicts with season and episode matches.
    """
    consequence = RemoveMatch

    def when(self, matches, context):
        to_remove = []
        for filepart in matches.markers.named('path'):
            screensize = matches.range(filepart.start, filepart.end, lambda match: match.name == 'screen_size', 0)
            if not screensize:
                continue

            conflicts = matches.conflicting(screensize, lambda match: match.name in ('season', 'episode'))
            if not conflicts:
                continue

            has_neighbor = False
            video_profile = matches.range(screensize.end, filepart.end, lambda match: match.name == 'video_profile', 0)
            if video_profile and not matches.holes(screensize.end, video_profile.start,
                                                   predicate=lambda h: h.value and h.value.strip(seps)):
                to_remove.extend(conflicts)
                has_neighbor = True

            previous = matches.previous(screensize, index=0, predicate=(
                lambda m: m.name in ('date', 'source', 'other', 'streaming_service')))
            if previous and not matches.holes(previous.end, screensize.start,
                                              predicate=lambda h: h.value and h.value.strip(seps)):
                to_remove.extend(conflicts)
                has_neighbor = True

            if not has_neighbor:
                to_remove.append(screensize)

        return to_remove
