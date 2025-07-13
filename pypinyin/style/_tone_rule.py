# -*- coding: utf-8 -*-
from __future__ import unicode_literals

"""
标调位置

    有 ɑ 不放过，

　　没 ɑ 找 o、e；

　　ɑ、o、e、i、u、ü

　　标调就按这顺序；

　　i、u 若是连在一起，

　　谁在后面就标谁。

http://www.hwjyw.com/resource/content/2010/06/04/8183.shtml
https://www.zhihu.com/question/23655297
https://github.com/mozillazg/python-pinyin/issues/160
http://www.pinyin.info/rules/where.html
"""

# TODO: 增加测试用例：使用 pinyin_dict 中的数据收集所有带声调拼音测试这个规则的正确性
#       1. 收集所有带声调拼音
#       2. 转换为数字声调拼音(tone3)，然后再转换为声调拼音
#       3. 比对转换后的声调拼音跟原始拼音，确保结果一致


def right_mark_index(pinyin_no_tone):
    """Return the index of the character that should be marked with a tone.
    
    According to the rules:
    1. If 'a' exists, mark it
    2. If no 'a', look for 'o', then 'e'
    3. Follow the priority: a, o, e, i, u, ü
    4. If 'i' and 'u' are together, mark the latter one
    
    Args:
        pinyin_no_tone: A string of pinyin without tone marks
        
    Returns:
        The index where the tone mark should be placed
    """
    pinyin = pinyin_no_tone.lower()
    
    # Priority order for vowels
    vowels = ['a', 'o', 'e', 'i', 'u', 'v', 'ü']  # 'v' is sometimes used to represent 'ü'
    
    # Special case for 'iu' and 'ui'
    if 'iu' in pinyin:
        return pinyin.find('u')
    if 'ui' in pinyin:
        return pinyin.find('i')
    
    # Check vowels in priority order
    for vowel in vowels:
        if vowel in pinyin:
            return pinyin.find(vowel)
    
    # If no vowels found (shouldn't happen in valid pinyin)
    return -1