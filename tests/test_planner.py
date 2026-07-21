from planner_agent import planner_node


def test_planner():

    result = planner_node({

        "user_query":
        "Plan a 5 day trip to Tokyo with budget 100000"

    })

    assert result["city"] == "Tokyo"

    assert result["days"] == 5

    assert isinstance(
        result["interests"],
        list
    )