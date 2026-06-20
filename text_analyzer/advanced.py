import re

from text_analyzer.core import TextAnalyzer

POSITIVE_WORDS = {
    'good', 'great', 'awesome', 'love', 'excellent',
    'happy', 'wonderful', 'fantastic', 'best', 'nice'
}

NEGATIVE_WORDS = {
    'bad', 'terrible', 'awful', 'hate', 'worst',
    'sad', 'horrible', 'poor', 'ugly', 'boring'
}


class SocialTextAnalyzer(TextAnalyzer):
    """SNS 텍스트를 분석하는 클래스. TextAnalyzer를 상속받는다.

    해시태그, 멘션 추출 및 감정 분석 기능을 제공한다.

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
        # 참고: Python 공식 문서 - re 모듈 (https://docs.python.org/3/library/re.html)
        # Claude(AI)의 도움을 받아 작성. #으로 시작하는 단어를 찾는 패턴
        return re.findall(r'#\w+', self.text)

    def extract_mentions(self):
        """텍스트에서 멘션(@)을 추출한다.

        :return: 멘션 문자열의 리스트

        >>> analyzer = SocialTextAnalyzer("Hello @alice and @bob!")
        >>> analyzer.extract_mentions()
        ['@alice', '@bob']
        """
        # 참고: Python 공식 문서 - re 모듈 (https://docs.python.org/3/library/re.html)
        # Claude(AI)의 도움을 받아 작성. #으로 시작하는 단어를 찾는 패턴
        return re.findall(r'@\w+', self.text)

    def sentiment_score(self):
        """텍스트의 감정 점수를 계산한다.

        긍정 단어는 +1점, 부정 단어는 -1점으로 계산한다.
        최종 점수가 양수면 긍정, 음수면 부정, 0이면 중립이다.

        :return: 감정 점수 (int)

        >>> analyzer = SocialTextAnalyzer("great and awesome but bad")
        >>> analyzer.sentiment_score()
        1
        """
        score = 0
        for word in self._words:
            if word in POSITIVE_WORDS:
                score += 1
            elif word in NEGATIVE_WORDS:
                score -= 1
        return score
