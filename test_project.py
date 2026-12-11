import pytest

import config
import main


def test_정상_행은_그대로_남는다():
    행 = {"날짜": "2026-03-21", "항목": "문화", "금액": "57373"}

    남김, 버림 = main.정제([행], config.설정())

    assert 남김 == [("2026-03-21", "문화", 57373)]
    assert sum(버림.values()) == 0


def test_빈_금액은_버린다():
    행 = {"날짜": "2026-03-06", "항목": "식비", "금액": ""}

    남김, 버림 = main.정제([행], config.설정())

    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1


@pytest.mark.parametrize(
    "금액, 남는가",
    [("0", True), ("1", True), ("99999", True), ("100000", True), ("100001", False), ("-1", False)],
)
def test_경계값_최댓값은_포함된다(금액, 남는가):
    행 = {"날짜": "2026-03-26", "항목": "식비", "금액": 금액}

    남김, 버림 = main.정제([행], config.설정())

    assert (len(남김) == 1) == 남는가
    assert 버림["범위 밖"] == (0 if 남는가 else 1)


def test_없는_파일을_읽으면_예외가_발생한다(tmp_path):
    경로 = tmp_path / "없는.csv"

    with pytest.raises(FileNotFoundError):
        main.읽기(경로)


def test_쉼표가_포함된_금액은_정수로_변환된다():
    행 = {"날짜": "2026-03-16", "항목": "교통", "금액": "44,576"}

    남김, 버림 = main.정제([행], config.설정())

    assert 남김 == [("2026-03-16", "교통", 44576)]
    assert sum(버림.values()) == 0