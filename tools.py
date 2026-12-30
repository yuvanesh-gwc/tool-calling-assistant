orders = {
    "ORD101": "Shipped",
    "ORD102": "Processing",
    "ORD103": "Delivered",
    "ORD104": "Cancelled",
}

def get_order_status(order_id: str) -> str:
    return orders.get(order_id, "Order not found")