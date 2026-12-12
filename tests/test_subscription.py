import pytest

from src import subscription
from src.subscription import activate, get_plans, get_status, has_access


@pytest.fixture(autouse=True)
def clean_storage():
    subscription._subscriptions.clear()


def test_activate_gives_access():
    status = activate("u1", "month")
    assert status == {"active": True, "plan": "month"}
    assert has_access("u1") is True


def test_no_access_without_subscription():
    assert has_access("u2") is False
    assert get_status("u2") == {"active": False, "plan": None}


def test_activate_unknown_plan():
    with pytest.raises(ValueError):
        activate("u1", "week")


def test_activate_empty_user():
    with pytest.raises(ValueError):
        activate("", "month")


def test_get_plans_has_month_price():
    assert {"plan": "month", "price": 499} in get_plans()
