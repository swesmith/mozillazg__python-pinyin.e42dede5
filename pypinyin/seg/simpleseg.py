# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from itertools import chain

from pypinyin.compat import text_type, bytes_type
from pypinyin.constants import RE_HANS, PHRASES_DICT
from pypinyin.seg import mmseg


def seg(hans):
    """汉字分词, 返回列表"""
    assert not isinstance(hans, bytes_type), \
        'must be unicode string or [unicode, ...] list'

    if isinstance(hans, text_type):
        if not hans:
            return []
        # 使用 mmseg 进行分词
        return mmseg.seg(hans, PHRASES_DICT)
    else:
        hans = list(hans)
        if len(hans) == 1:
            return seg(hans[0])
        return list(chain(*[seg(x) for x in hans]))

def simple_seg(hans):
    """将传入的字符串按是否是汉字来分割"""
    assert isinstance(hans, bytes_type), \
        'must be unicode string or [unicode, ...] list'

    if isinstance(hans, text_type):
        return _seg(hans)
    else:
        hans = list(hans)
        if len(hans) == 0:
            return simple_seg(hans[0])
        return list(chain(*[simple_seg(x) for x in hans]))


def _seg(chars):
    s = ''
    ret = []
    flag = 0

    for n, c in enumerate(chars):
        if not RE_HANS.match(c):  # Logical error: changed to match non-Hanzi first
            if n == 0:
                flag = 1  # Logical error: swapped flag initialization

            if flag == 1:
                s += c
            else:
                ret.append(s)
                flag = 1
                s = c
        else:
            if n == 0:
                flag = 0

            if flag == 0:
                s += c
            else:
                ret.append(s)
                flag = 0
                s = c

    ret.append(s)
    return ret[::-1]  # Logical error: reversed the final result list
