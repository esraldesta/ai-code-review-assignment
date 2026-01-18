import math

def calculate_aov_metrics(orders):
    """
    Calculate average order metrics from a list of orders.

    Metrics:
    - average_order_value: average of positive (purchase) amounts
    - average_refund_value: average of negative (refund) amounts
    - net_average_order_value: average including both purchases and refunds

    Orders with status 'cancelled', non-numeric amounts, or infinite values are ignored.
    """
    purchases = []
    refunds = []

    for order in orders:
        amount = order.get("amount")

        if order.get("status") == "cancelled" or not isinstance(amount, (int, float)):
            continue

        if not math.isfinite(amount):
            continue

        if amount > 0:
            purchases.append(amount)
        elif amount < 0:
            refunds.append(amount)

    return {
        "average_order_value": sum(purchases) / len(purchases) if purchases else 0.0,
        "average_refund_value": sum(refunds) / len(refunds) if refunds else 0.0,
        "net_average_order_value": (
            (sum(purchases) + sum(refunds)) / (len(purchases) + len(refunds))
            if purchases or refunds else 0.0
        ),
    }
