#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
JSON Utils
"""
import json

from six import text_type
from rebulk.match import Match

class GuessitEncoder(json.JSONEncoder):
    """
    JSON Encoder for guessit response
    """

    def default(self, o):
        """TODO: Implement this function"""
        if isinstance(o, Match):
            result = {}
            if hasattr(o, 'value'):
                result['value'] = o.value
            if hasattr(o, 'name'):
                result['name'] = o.name
            if hasattr(o, 'start'):
                result['start'] = o.start
            if hasattr(o, 'end'):
                result['end'] = o.end
            if hasattr(o, 'raw_value'):
                result['raw_value'] = o.raw_value
            if hasattr(o, 'children') and o.children:
                result['children'] = o.children
            return result
        return super(GuessitEncoder, self).default(o)
