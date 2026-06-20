"""text_analyzer 패키지.

텍스트 분석 도구를 제공하는 패키지입니다.
기본 분석은 TextAnalyzer, SNS 특화 분석은 SocialTextAnalyzer를 사용하세요.

>>> from text_analyzer import TextAnalyzer
>>> analyzer = TextAnalyzer("hello world")
>>> analyzer.word_count()
2
"""

from text_analyzer.core import TextAnalyzer
from text_analyzer.advanced import SocialTextAnalyzer

__all__ = ['TextAnalyzer', 'SocialTextAnalyzer']
__version__ = '0.1.0'
__author__ = '박윤승'
