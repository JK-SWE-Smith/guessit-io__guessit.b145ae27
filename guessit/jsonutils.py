#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
JSON Utils
"""
import json

from six import text_type
from rebulk.match import Match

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
            ret = {
                'value': o.value,
                'start': o.start,
                'end': o.end,
                'name': o.name,
            }
            if o.pattern:
                ret['pattern'] = o.pattern
            if o.children:
                ret['children'] = o.children
            return ret
        return json.JSONEncoder.default(self, o)
