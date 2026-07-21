from tools import estimate_budget


def test_budget():

    result = estimate_budget(
        "Paris",
        4,
        300000
    )

    assert "Estimated Cost" in result