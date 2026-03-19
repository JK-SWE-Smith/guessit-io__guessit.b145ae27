#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Monkeypatch initialisation functions
"""

from collections import OrderedDict

from rebulk.match import Match


def monkeypatch_rebulk():
    """Monkeypatch rebulk classes"""

    @property
    @property
    def match_advanced(self):
        """
        Build advanced dict from match
        :param self:
        :return:
        """
        ret = OrderedDict()
        ret['value'] = self.value
        ret['start'] = self.start
        ret['end'] = self.end
        ret['name'] = self.name
        if hasattr(self, 'raw') and self.raw:
            ret['raw'] = self.raw
        if hasattr(self, 'pattern') and self.pattern:
            ret['pattern'] = self.pattern
        if hasattr(self, 'tags') and self.tags:
            ret['tags'] = self.tags
        return ret

    Match.advanced = match_advanced
