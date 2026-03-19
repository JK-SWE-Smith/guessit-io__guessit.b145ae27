#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Words utils
"""
from collections import namedtuple

from . import seps

_Word = namedtuple('_Word', ['span', 'value'])


def iter_words(string):
    """
    Iterate on all words in a string
    :param string:
    :type string:
    :return:
    :rtype: iterable[str]
    """
    if not string:
        return
    
    # Get separators from seps module
    # Try common attribute names for separators
    separators = getattr(seps, 'SEPARATORS', None) or getattr(seps, 'separators', None) or getattr(seps, 'chars', None)
    
    # Fall back to default whitespace if no separators found
    if not separators:
        separators = set(' \t\n\r\f\v')
    
    i = 0
    n = len(string)
    
    while i < n:
        # Skip separators
        while i < n and string[i] in separators:
            i += 1
        
        if i >= n:
            break
        
        # Found start of a word
        start = i
        
        # Find end of word
        while i < n and string[i] not in separators:
            i += 1
        
        end = i
        
        # Yield the word with its span
        yield _Word(span=(start, end), value=string[start:end])
