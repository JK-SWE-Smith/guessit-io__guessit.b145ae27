#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API functions that can be used by external software
"""

import os
import traceback
from collections import OrderedDict
from copy import deepcopy
from pathlib import Path

from rebulk.introspector import introspect

from .__version__ import __version__
from .options import parse_options, load_config, merge_options
from .rules import rebulk_builder


class GuessitException(Exception):
    """
    Exception raised when guessit fails to perform a guess because of an internal error.
    """

    def __init__(self, string, options):
        super().__init__("An internal error has occurred in guessit.\n"
                         "===================== Guessit Exception Report =====================\n"
                         f"version={__version__}\n"
                         f"string={str(string)}\n"
                         f"options={str(options)}\n"
                         "--------------------------------------------------------------------\n"
                         f"{traceback.format_exc()}"
                         "--------------------------------------------------------------------\n"
                         "Please report at "
                         "https://github.com/guessit-io/guessit/issues.\n"
                         "====================================================================")

        self.string = string
        self.options = options


def configure(options=None, rules_builder=None, force=False):
    """
    Load configuration files and initialize rebulk rules if required.

    :param options:
    :type options: dict
    :param rules_builder:
    :type rules_builder:
    :param force:
    :type force: bool
    :return:
    """
    default_api.configure(options, rules_builder=rules_builder, force=force)


def reset():
    """
    Reset api internal state.
    """
    default_api.reset()


def guessit(string, options=None):
    """
    Retrieves all matches from string as a dict
    :param string: the filename or release name
    :type string: str
    :param options:
    :type options: str|dict
    :return:
    :rtype:
    """
    return default_api.guessit(string, options)


def properties(options=None):
    """
    Retrieves all properties with possible values that can be guessed
    :param options:
    :type options: str|dict
    :return:
    :rtype:
    """
    return default_api.properties(options)


def suggested_expected(titles, options=None):
    """
    Return a list of suggested titles to be used as `expected_title` based on the list of titles
    :param titles: the filename or release name
    :type titles: list|set|dict
    :param options:
    :type options: str|dict
    :return:
    :rtype: list of str
    """
    return default_api.suggested_expected(titles, options)


class GuessItApi:
    """
    An api class that can be configured with custom Rebulk configuration.
    """

    def __init__(self):
        """Default constructor."""
        self._configured = False
        self._rebulk = None
        self._options = None

    def reset(self):
        """
        Reset api internal state.
        """
        self._configured = False
        self._rebulk = None
        self._options = None

    @classmethod
    def _fix_encoding(cls, value):
        """Fix encoding of the value if needed."""
        if isinstance(value, bytes):
            for encoding in ('utf-8', 'latin-1'):
                try:
                    return value.decode(encoding)
                except UnicodeDecodeError:
                    continue
            return value.decode('utf-8', errors='replace')
        if isinstance(value, str):
            return value
        return str(value)

    @classmethod
    def _has_same_properties(cls, dic1, dic2, values):
        """Check if both dicts have the same values for the given keys."""
        for value in values:
            if dic1.get(value) != dic2.get(value):
                return False
        return True

    def configure(self, options=None, rules_builder=None, force=False,
        sanitize_options=True):
        """
        Load configuration files and initialize rebulk rules if required.

        :param options:
        :type options: str|dict
        :param rules_builder:
        :type rules_builder:
        :param force:
        :type force: bool
        :param sanitize_options:
        :type force: bool
        :return:
        :rtype: dict
        """
        if not force and self._configured:
            return self._options

        options = parse_options(options, sanitize=sanitize_options)
        self._options = load_config(options)
        self._options = merge_options(self._options, options)

        if rules_builder is None:
            rules_builder = rebulk_builder

        self._rebulk = rules_builder(self._options)
        self._configured = True
        return self._options

    def guessit(self, string, options=None):
        """
        Retrieves all matches from string as a dict
        :param string: the filename or release name
        :type string: str|Path
        :param options:
        :type options: str|dict
        :return:
        :rtype:
        """
        if not self._configured:
            self.configure(options)
            options = self._options
        else:
            options = parse_options(options, sanitize=True)
            options = merge_options(deepcopy(self._options), options)

        string = self._fix_encoding(string)

        try:
            matches = self._rebulk.match(string)
        except Exception:
            raise GuessItException(string, options)

        ret = OrderedDict()
        for name, match in matches.items():
            if len(match) > 1:
                ret[name] = [m.value for m in match]
            else:
                ret[name] = match[0].value

        return ret

    def properties(self, options=None):
        """
        Grab properties and values that can be generated.
        :param options:
        :type options:
        :return:
        :rtype:
        """
        if not self._configured:
            self.configure(options)
            options = self._options
        else:
            options = parse_options(options, sanitize=True)
            options = merge_options(deepcopy(self._options), options)

        ret = introspect(self._rebulk)
        return ret

    def suggested_expected(self, titles, options=None):
        """
        Return a list of suggested titles to be used as `expected_title` based on the list of titles
        :param titles: the filename or release name
        :type titles: list|set|dict
        :param options:
        :type options: str|dict
        :return:
        :rtype: list of str
        """
        if not self._configured:
            self.configure(options)
            options = self._options
        else:
            options = parse_options(options, sanitize=True)
            options = merge_options(deepcopy(self._options), options)

        if isinstance(titles, dict):
            titles = titles.keys()
        else:
            titles = set(titles)

        return list(titles)


default_api = GuessItApi()
