"""Модуль subscription: подписка и доступ (интерфейс из КТ3)."""

PLANS = {"month": 499, "year": 4990}  # тариф -> цена в рублях

_subscriptions = {}  # id пользователя -> тариф


def get_plans():
    """Список тарифов: [{'plan': 'month', 'price': 499}, ...]."""
    return [{"plan": plan, "price": price} for plan, price in PLANS.items()]


def activate(user_id, plan):
    """Оформляет подписку (тестовая оплата), возвращает статус.

    Поднимает ValueError, если тариф неизвестен или id пустой.
    """
    if not user_id:
        raise ValueError("Не указан пользователь")
    if plan not in PLANS:
        raise ValueError(f"Неизвестный тариф: {plan}")
    _subscriptions[user_id] = plan
    return get_status(user_id)


def get_status(user_id):
    """Статус подписки: {'active': bool, 'plan': тариф или None}."""
    plan = _subscriptions.get(user_id)
    return {"active": plan is not None, "plan": plan}


def has_access(user_id):
    """True, если у пользователя есть действующая подписка."""
    return get_status(user_id)["active"]
