"""Gate tests for the Wi-Fi router excuse entry."""

from main import LINE, check


def test_line_passes_gate():
    check(LINE)


def test_line_is_one_line_under_180():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE


def test_line_is_router_excuse_at_99():
    for detail in ("99%", "unplug", "printer"):
        assert detail in LINE


if __name__ == "__main__":
    test_line_passes_gate()
    test_line_is_one_line_under_180()
    test_line_is_router_excuse_at_99()
    print(f"all tests passed ({len(LINE)} chars)")
