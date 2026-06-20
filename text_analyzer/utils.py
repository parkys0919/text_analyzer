def load_text_file(path):
    """텍스트 파일을 읽어 문자열로 반환한다.

    :param path: 읽을 파일의 경로 문자열
    :return: 파일 내용 문자열
    :raises FileNotFoundError: 파일이 존재하지 않을 때

    >>> import tempfile, os
    >>> f = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    >>> _ = f.write("hello world")
    >>> f.close()
    >>> load_text_file(f.name)
    'hello world'
    """
    # 참고: Python 공식 문서 - Built-in Functions: open()
    # (https://docs.python.org/3/library/functions.html#open)
    # Claude(AI)의 도움을 받아 작성. 파일을 읽어 문자열로 반환
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def format_frequency(freq_dict):
    """단어 빈도 딕셔너리를 보기 좋은 문자열로 변환한다.

    :param freq_dict: {단어: 횟수} 형태의 딕셔너리
    :return: 형식화된 문자열

    >>> format_frequency({'apple': 3, 'banana': 1})
    'apple: 3\\nbanana: 1'
    """
    lines = [f"{word}: {count}" for word, count in freq_dict.items()]
    return '\n'.join(lines)
