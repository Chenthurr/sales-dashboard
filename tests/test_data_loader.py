import pandas as pd

from utils.data_loader import filter_data, get_summary_stats


def sample_frame():
    return pd.DataFrame(
        {
            "Order Date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-02-01"]),
            "Region": ["East", "West", "East"],
            "Category": ["Furniture", "Technology", "Furniture"],
            "Segment": ["Consumer", "Corporate", "Consumer"],
            "Sales": [100.0, 200.0, 50.0],
            "Profit": [10.0, -20.0, 5.0],
            "Order ID": ["A", "B", "A"],
            "Quantity": [1, 2, 1],
            "Discount": [0.0, 0.2, 0.1],
        }
    )


def test_filter_data_applies_date_region_category_and_segment_filters():
    frame = sample_frame()
    result = filter_data(
        frame,
        "2024-01-01",
        "2024-01-31",
        ["East"],
        ["Furniture"],
        ["Consumer"],
    )
    assert len(result) == 1
    assert result.iloc[0]["Order ID"] == "A"


def test_filter_data_does_not_modify_source_frame():
    frame = sample_frame()
    before = frame.copy(deep=True)
    filter_data(frame, "2024-01-01", "2024-02-01", ["East"], ["Furniture"])
    pd.testing.assert_frame_equal(frame, before)


def test_summary_stats_uses_unique_orders_for_average_order_value():
    frame = sample_frame()
    stats = get_summary_stats(frame)
    assert stats["total_sales"] == 350.0
    assert stats["total_profit"] == -5.0
    assert stats["total_orders"] == 2
    assert stats["avg_order_value"] == 175.0
    assert stats["total_quantity"] == 4
