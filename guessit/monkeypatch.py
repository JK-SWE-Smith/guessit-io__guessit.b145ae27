#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Monkeypatch initialisation functions
"""

from collections import OrderedDict

from rebulk.match import Match


def monkeypatch_rebulk():
    """Monkeypatch rebulk classes"""
    from rebulk.match import Match
    
    # Add a to_dict method to Match class if it doesn't exist
    if not hasattr(Match, 'to_dict'):
        def to_dict(self):
            return {
                'start': self.start,
                'end': self.end,
                'value': self.value,
                'name': self.name
            }
        Match.to_dict = to_dict
