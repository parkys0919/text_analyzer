import pytest

from text_analyzer.core import TextAnalyzer


# ────────────────────────────
# 정상 케이스 (5개)
# ────────────────────────────

def test_word_count_basic():
    """일반 문장의 단어 수를 올바르게 센다."""
    analyzer = TextAnalyzer("PARK YUN SEUNG LEE JU HO SEONG YEUNG JIN")
    assert analyzer.word_count() == 9


def test_word_count_with_punctuation():
    """특수문자가 포함된 문장에서도 단어 수를 올바르게 센다."""
    analyzer = TextAnalyzer("pizza, chicken! hamburger.")
    assert analyzer.word_count() == 3


def test_word_frequency_basic():
    """단어 빈도를 올바르게 계산한다."""
    analyzer = TextAnalyzer("pizza pizza chicken kimchi pizza")
    assert analyzer.word_frequency() == {
        'pizza': 3,
        'chicken': 1,
        'kimchi': 1
    }


def test_word_frequency_case_insensitive():
    """대소문자가 달라도 같은 단어로 처리한다."""
    analyzer = TextAnalyzer("Park PARK park")
    assert analyzer.word_frequency() == {'park': 3}


def test_most_common_basic():
    """가장 많이 등장한 단어를 올바르게 반환한다."""
    analyzer = TextAnalyzer(
        "pizza pizza pizza chicken chicken hamburger"
    )
    result = analyzer.most_common(2)
    assert result[0] == ('pizza', 3)
    assert result[1] == ('chicken', 2)


# ────────────────────────────
# 엣지 케이스 (3개)
# ────────────────────────────

def test_word_count_empty_string():
    """빈 문자열이 입력되면 단어 수가 0이다."""
    analyzer = TextAnalyzer("")
    assert analyzer.word_count() == 0


def test_word_frequency_empty_string():
    """빈 문자열이 입력되면 빈 딕셔너리를 반환한다."""
    analyzer = TextAnalyzer("")
    assert analyzer.word_frequency() == {}


def test_most_common_n_larger_than_words():
    """n이 단어 수보다 커도 오류 없이 전체 단어를 반환한다."""
    analyzer = TextAnalyzer("goguma gamja gyul")
    result = analyzer.most_common(100)
    assert len(result) == 3