# text_analyzer

텍스트를 분석하는 Python 패키지입니다.  
단어 빈도 분석부터 SNS 해시태그·멘션 추출, 감정 분석까지 제공합니다.

---

## 설치 방법

```bash
git clone https://github.com/parkys0919/text_analyzer_project.git
cd text_analyzer_project
pip install .
```

---

## 빠른 시작

```python
from text_analyzer import TextAnalyzer, SocialTextAnalyzer

# 기본 분석
analyzer = TextAnalyzer("Python is great and Python is fun")
print(analyzer.word_count())       # 7
print(analyzer.most_common(3))     # [('python', 2), ('is', 2), ('great', 1)]

# SNS 분석
social = SocialTextAnalyzer("I love #python @guido great awesome")
print(social.extract_hashtags())   # ['#python']
print(social.extract_mentions())   # ['@guido']
print(social.sentiment_score())    # 2
```

---

## 주요 기능

| 클래스 | 메서드 | 설명 |
|---|---|---|
| `TextAnalyzer` | `word_count()` | 전체 단어 수 반환 |
| `TextAnalyzer` | `word_frequency()` | 단어별 빈도 딕셔너리 반환 |
| `TextAnalyzer` | `most_common(n)` | 상위 n개 단어 반환 |
| `SocialTextAnalyzer` | `extract_hashtags()` | 해시태그 리스트 반환 |
| `SocialTextAnalyzer` | `extract_mentions()` | 멘션 리스트 반환 |
| `SocialTextAnalyzer` | `sentiment_score()` | 감정 점수 반환 |

---

## 테스트 실행 방법

```bash
pip install pytest
pytest
```

모든 테스트를 통과하면 이와 같이 출력됩니다.

```
==================== 13 passed in 0.12s ====================
```

---

## 작성자

- 이름: 박윤승
- 이메일: part44450@gmail.com
- GitHub: https://github.com/parkys0919