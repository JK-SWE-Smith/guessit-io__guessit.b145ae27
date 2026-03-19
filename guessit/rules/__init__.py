#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Rebulk object default builder
"""
from rebulk import Rebulk

from .markers.path import path
from .markers.groups import groups

from .properties.episodes import episodes
from .properties.container import container
from .properties.source import source
from .properties.video_codec import video_codec
from .properties.audio_codec import audio_codec
from .properties.screen_size import screen_size
from .properties.website import website
from .properties.date import date
from .properties.title import title
from .properties.episode_title import episode_title
from .properties.language import language
from .properties.country import country
from .properties.release_group import release_group
from .properties.streaming_service import streaming_service
from .properties.other import other
from .properties.size import size
from .properties.bit_rate import bit_rate
from .properties.edition import edition
from .properties.cd import cd
from .properties.bonus import bonus
from .properties.film import film
from .properties.part import part
from .properties.crc import crc
from .properties.mimetype import mimetype
from .properties.type import type_

from .processors import processors


def rebulk_builder(config):
    """
    Default builder for main Rebulk object used by api.
    :return: Main Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk()
    
    # Add markers
    rebulk = path(rebulk, config)
    rebulk = groups(rebulk, config)
    
    # Add properties
    rebulk = episodes(rebulk, config)
    rebulk = container(rebulk, config)
    rebulk = source(rebulk, config)
    rebulk = video_codec(rebulk, config)
    rebulk = audio_codec(rebulk, config)
    rebulk = screen_size(rebulk, config)
    rebulk = website(rebulk, config)
    rebulk = date(rebulk, config)
    rebulk = title(rebulk, config)
    rebulk = episode_title(rebulk, config)
    rebulk = language(rebulk, config)
    rebulk = country(rebulk, config)
    rebulk = release_group(rebulk, config)
    rebulk = streaming_service(rebulk, config)
    rebulk = other(rebulk, config)
    rebulk = size(rebulk, config)
    rebulk = bit_rate(rebulk, config)
    rebulk = edition(rebulk, config)
    rebulk = cd(rebulk, config)
    rebulk = bonus(rebulk, config)
    rebulk = film(rebulk, config)
    rebulk = part(rebulk, config)
    rebulk = crc(rebulk, config)
    rebulk = mimetype(rebulk, config)
    rebulk = type_(rebulk, config)
    
    # Add processors
    rebulk = processors(rebulk, config)
    
    return rebulk
