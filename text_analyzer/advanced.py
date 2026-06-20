import re

from text_analyzer.core import TextAnalyzer


class SocialTextAnalyzer(TextAnalyzer):
    """SNS 텍스트를 분석하는 클래스. TextAnalyzer를 상속받는다.

    해시태그, 멘션 추출 등 SNS 특화 기능을 제공한다.

    :ivar text: 분석할 원본 텍스트 (부모로부터 상속)
    :ivar _words: 정제된 단어 리스트 (부모로부터 상속)

    >>> analyzer = SocialTextAnalyzer("I love #python @guido")
    >>> analyzer.word_count()
    4
    """

    def __init__(self, text):
        """SocialTextAnalyzer 초기화.

        :param text: 분석할 SNS 텍스트 문자열
        """
        super().__init__(text)

    def extract_hashtags(self):
        """텍스트에서 해시태그(#)를 추출한다.

        :return: 해시태그 문자열의 리스트

        >>> analyzer = SocialTextAnalyzer("I love #python and #coding")
        >>> analyzer.extract_hashtags()
        ['#python', '#coding']
        """
        return re.findall(r'#\w+', self.text)

    def extract_mentions(self):
        """텍스트에서 멘션(@)을 추출한다.

        :return: 멘션 문자열의 리스트

        >>> analyzer = SocialTextAnalyzer("Hello @alice and @bob!")
        >>> analyzer.extract_mentions()
        ['@alice', '@bob']
        """
        return re.findall(r'@\w+', self.text)