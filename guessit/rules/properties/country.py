#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
country property
"""
# pylint: disable=no-member
import babelfish

from rebulk import Rebulk
from ..common.pattern import is_disabled
from ..common.words import iter_words


def country(config, common_words):
    """
    Builder for rebulk object.

    :param config: rule configuration
    :type config: dict
    :param common_words: common words
    :type common_words: set
    :return: Created Rebulk object
    :rtype: Rebulk
    """
    rebulk = Rebulk(disabled=lambda context: is_disabled(context, 'country'))
    rebulk = rebulk.defaults(name='country')

    def find_countries(string, context=None):
        """
        Find countries in given string.
        """
        allowed_countries = context.get('allowed_countries') if context else None
        return CountryFinder(allowed_countries, common_words).find(string)

    rebulk.functional(find_countries,
                      #  Prefer language and any other property over country if not US or GB.
                      conflict_solver=lambda match, other: match
                      if other.name != 'language' or match.value not in (babelfish.Country('US'),
                                                                         babelfish.Country('GB'))
                      else other,
                      properties={'country': [None]},
                      disabled=lambda context: not context.get('allowed_countries'))

    babelfish.country_converters['guessit'] = GuessitCountryConverter(config['synonyms'])

    return rebulk


class GuessitCountryConverter(babelfish.CountryReverseConverter):  # pylint: disable=missing-docstring
    def __init__(self, synonyms):
        self.guessit_exceptions = {}

        for alpha2, synlist in synonyms.items():
            for syn in synlist:
                self.guessit_exceptions[syn.lower()] = alpha2

    @property
    def codes(self):  # pylint: disable=missing-docstring
        return (babelfish.country_converters['name'].codes |
                frozenset(babelfish.COUNTRIES.values()) |
                frozenset(self.guessit_exceptions.keys()))

    def convert(self, alpha2):
        if alpha2 == 'GB':
            return 'UK'
        return str(babelfish.Country(alpha2))

    def reverse(self, name):  # pylint:disable=arguments-renamed
        # exceptions come first, as they need to override a potential match
        # with any of the other guessers
        try:
            return self.guessit_exceptions[name.lower()]
        except KeyError:
            pass

        try:
            return babelfish.Country(name.upper()).alpha2
        except ValueError:
            pass

        for conv in [babelfish.Country.fromname]:
            try:
                return conv(name).alpha2
            except babelfish.CountryReverseError:
                pass

        raise babelfish.CountryReverseError(name)


class CountryFinder:
    """Helper class to search and return country matches."""

    def __init__(self, allowed_countries, common_words):
        """TODO: Implement this function"""
        self.allowed_countries = allowed_countries
        self.common_words = common_words

    def find(self, string):
        """Return all matches for country."""
        """TODO: Implement this function"""
        matches = []
        for word, start, end in iter_words(string):
            if word.lower() in self.common_words:
                continue
            try:
                country = babelfish.Country(word)
                if self.allowed_countries is None or country in self.allowed_countries:
                    matches.append(self._to_rebulk_match(word, country))
            except ValueError:
                # Try with the guessit converter which has more synonyms
                try:
                    alpha2 = babelfish.country_converters['guessit'].reverse(word)
                    country = babelfish.Country(alpha2)
                    if self.allowed_countries is None or country in self.allowed_countries:
                        matches.append(self._to_rebulk_match(word, country))
                except (ValueError, babelfish.CountryReverseError):
                    pass
        return matches

    @classmethod
    def _to_rebulk_match(cls, word, value):
        """TODO: Implement this function"""
        from rebulk.match import Match
        return Match(word, value=value)
