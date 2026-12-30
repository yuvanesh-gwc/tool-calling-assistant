from tools import get_order_status


def test_shipped_order():
    assert get_order_status("ORD101") == "Shipped"


def test_processing_order():
    assert get_order_status("ORD102") == "Processing"


def test_delivered_order():
    assert get_order_status("ORD103") == "Delivered"


def test_cancelled_order():
    assert get_order_status("ORD104") == "Cancelled"


def test_invalid_order():
    assert get_order_status("ORD999") == "Order not found"