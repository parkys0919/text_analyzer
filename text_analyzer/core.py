class TextAnalyzer:
    """텍스트를 분석하는 기본 클래스.

    :ivar text: 분석할 원본 텍스트
    :ivar _words: 텍스트를 단어로 나눈 리스트 (내부용)

    >>> analyzer = TextAnalyzer("hello world hello")
    >>> analyzer.word_count()
    3
    """

    def __init__(self, text):
        """TextAnalyzer 초기화.

        :param text: 분석할 텍스트 문자열
        """
        self.text = text
        self._words = text.split()

    def word_count(self):
        """텍스트의 전체 단어 수를 반환한다.

        :return: 단어 수 (int)

        >>> analyzer = TextAnalyzer("apple banana apple")
        >>> analyzer.word_count()
        3
        """
        return len(self._words)

    def word_frequency(self):
        """각 단어의 등장 횟수를 딕셔너리로 반환한다.

        :return: {단어: 횟수} 형태의 딕셔너리

        >>> analyzer = TextAnalyzer("apple banana apple")
        >>> analyzer.word_frequency()
        {'apple': 2, 'banana': 1}
        """
        frequency = {}
        for word in self._words:
            if word in frequency:
                frequency[word] += 1
            else:
                frequency[word] = 1
        return frequency

    def most_common(self, n=5):
        """가장 많이 등장한 단어 n개를 반환한다.

        :param n: 반환할 단어 수 (기본값 5)
        :return: (단어, 횟수) 튜플의 리스트

        >>> analyzer = TextAnalyzer("apple banana apple cherry apple")
        >>> analyzer.most_common(2)
        [('apple', 3), ('banana', 1)]
        """
        frequency = self.word_frequency()
        sorted_words = sorted(
            frequency.items(),
            key=lambda x: x[1],
            reverse=True
        )
        return sorted_words[:n]