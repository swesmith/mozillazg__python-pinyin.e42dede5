# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import re

from pypinyin import Style
from pypinyin.contrib._tone_rule import right_mark_index


_re_number = re.compile(r'\d')


class NeutralToneWith5Mixin(object):
    """声调使用数字表示的相关拼音风格下的结果使用 5 标识轻声。

    使用方法::

        from pypinyin import lazy_pinyin, Style
        from pypinyin.contrib.neutral_tone import NeutralToneWith5Mixin
        from pypinyin.converter import DefaultConverter
        from pypinyin.core import Pinyin

        # 原来的结果中不会标识轻声
        print(lazy_pinyin('好了', style=Style.TONE2))
        # 输出: ['ha3o', 'le']


        class MyConverter(NeutralToneWith5Mixin, DefaultConverter):
            pass

        my_pinyin = Pinyin(MyConverter())
        pinyin = my_pinyin.pinyin
        lazy_pinyin = my_pinyin.lazy_pinyin

        #  新的结果中使用 ``5`` 标识轻声
        print(lazy_pinyin('好了', style=Style.TONE2))
        # 输出: ['ha3o', 'le5']

        print(pinyin('好了', style=Style.TONE2))
        # 输出：[['ha3o'], ['le5']]


    """

    NUMBER_TONE = (Style.TONE2, Style.TONE3, Style.FINALS_TONE2,
                   Style.FINALS_TONE3)
    NUMBER_AT_END = (Style.TONE3, Style.FINALS_TONE3)

    def post_convert_style(self, han, orig_pinyin, converted_pinyin, style,
        strict, **kwargs):
        """处理拼音风格，为使用数字表示声调的拼音风格的轻声加上 5。"""
        if (style in self.NUMBER_TONE and
                not _re_number.search(converted_pinyin)):
            # 轻声的拼音不包含声调数字，在根据风格处理后，还需要补充一个表示轻声的数字 5
            if style in self.NUMBER_AT_END:
                # 在最后加上 5
                converted_pinyin = '{}{}'.format(converted_pinyin, '5')
            else:
                # 在声母之后加上 5
                index = right_mark_index(converted_pinyin)
                converted_pinyin = '{}{}{}'.format(
                    converted_pinyin[:index], '5', converted_pinyin[index:])
        return converted_pinyin