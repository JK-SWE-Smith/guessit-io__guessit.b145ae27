"""
Match processors
"""
from guessit.rules.common import seps


def strip(match, chars=seps):
    if not match:
        return False
    while match.input_string[match.start] in chars:
        match.start += 1
    return None
    """
    Strip given characters from match.

    :param chars:
    :param match:
    :return:
    """
    while match.input_string[match.end - 1] in chars:
        match.end -= 1
