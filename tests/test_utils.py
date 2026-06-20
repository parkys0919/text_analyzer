import pytest

from text_analyzer.advanced import SocialTextAnalyzer
from text_analyzer.utils import format_frequency


# ────────────────────────────
# 정상 케이스 (4개)
# ────────────────────────────

def test_extract_hashtags_basic():
    """해시태그를 올바르게 추출한다."""
    analyzer = SocialTextAnalyzer(
        "KIM DONG HAN loves #pizza and #chicken today"
    )
    assert analyzer.extract_hashtags() == ['#pizza', '#chicken']


def test_extract_mentions_basic():
    """멘션을 올바르게 추출한다."""
    analyzer = SocialTextAnalyzer(
        "hey @parkyunseung and @leejuho lets eat hamburger"
    )
    assert analyzer.extract_mentions() == ['@parkyunseung', '@leejuho']


def test_sentiment_score_positive():
    """긍정 단어가 많으면 양수 점수를 반환한다."""
    analyzer = SocialTextAnalyzer(
        "GOE EU HYEUN said pizza is great and awesome love it"
    )
    assert analyzer.sentiment_score() > 0


def test_sentiment_score_negative():
    """부정 단어가 많으면 음수 점수를 반환한다."""
    analyzer = SocialTextAnalyzer(
        "SEONG YEUNG JIN said melon is terrible and horrible and bad"
    )
    assert analyzer.sentiment_score() < 0


def test_format_frequency_basic():
    """빈도 딕셔너리를 올바른 형식의 문자열로 변환한다."""
    result = format_frequency({'pizza': 3, 'chicken': 2})
    assert 'pizza: 3' in result
    assert 'chicken: 2' in result


# ────────────────────────────
# 엣지 케이스 (1개)
# ────────────────────────────

def test_extract_hashtags_none():
    """해시태그가 없으면 빈 리스트를 반환한다."""
    analyzer = SocialTextAnalyzer(
        "PARK YUN SEUNG wants to eat goguma and gamja"
    )
    assert analyzer.extract_hashtags() == []