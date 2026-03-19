#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Comparators
"""

from functools import cmp_to_key


def marker_comparator_predicate(match):
    """
    Match predicate used in comparator
    """
    return (
            not match.private
            and match.name not in ('proper_count', 'title')
            and not (match.name == 'container' and 'extension' in match.tags)
            and not (match.name == 'other' and match.value == 'Rip')
    )


def marker_weight(matches, marker, predicate):
    """
    Compute the comparator weight of a marker
    :param matches:
    :param marker:
    :param predicate:
    :return:
    """
    # Filter matches using the predicate
    valid_matches = [m for m in matches if predicate(m)]
    
    # Count matches that are associated with the marker
    # and combine with marker length for secondary sorting
    matches_count = sum(1 for m in valid_matches if m.marker == marker)
    
    # Weight is a tuple: (matches_count, length)
    # Higher matches count is better, longer marker length is better as secondary
    return (matches_count, len(marker))


def marker_comparator(matches, markers, predicate):
    """
    Builds a comparator that returns markers sorted from the most valuable to the less.

    Take the parts where matches count is higher, then when length is higher, then when position is at left.

    :param matches:
    :type matches:
    :param markers:
    :param predicate:
    :return:
    :rtype:
    """
    def compare(a, b):
        # First criterion: matches count (weight) - higher comes first
        weight_a = marker_weight(matches, a, predicate)
        weight_b = marker_weight(matches, b, predicate)
        
        if weight_a != weight_b:
            # Higher weight should come first (return negative)
            return weight_b - weight_a
        
        # Second criterion: length - longer comes first
        len_a = a.span[1] - a.span[0]
        len_b = b.span[1] - b.span[0]
        
        if len_a != len_b:
            # Longer length should come first (return negative)
            return len_b - len_a
        
        # Third criterion: position - leftmost comes first
        # Earlier position should come first (return negative)
        return a.span[0] - b.span[0]
    
    return compare


def marker_sorted(markers, matches, predicate=marker_comparator_predicate):
    """
    Sort markers from matches, from the most valuable to the less.

    :param markers:
    :type markers:
    :param matches:
    :type matches:
    :param predicate:
    :return:
    :rtype:
    """
    return sorted(markers, key=cmp_to_key(marker_comparator(matches, markers, predicate=predicate)))
