import pytest

from guardrails import validate_query
from guardrails import validate_output


def test_valid_query():

    assert validate_query(
        "Plan a trip to Paris"
    )


def test_empty_query():

    with pytest.raises(ValueError):
        validate_query("")


def test_long_query():

    with pytest.raises(ValueError):
        validate_query("a"*1000)


def test_blocked_query():

    with pytest.raises(ValueError):
        validate_query(
            "hack airport system"
        )


def test_valid_output():

    text = (
        "This is a detailed itinerary "
        "covering attractions, hotels "
        "restaurants and transportation."
    )

    assert validate_output(text)


def test_sensitive_output():

    with pytest.raises(ValueError):

        validate_output(
            "API Key is abc123"
        )