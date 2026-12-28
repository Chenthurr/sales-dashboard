import pandas as pd

from utils.charts import discount_impact


def test_discount_chart_does_not_mutate_input_dataframe():
    frame = pd.DataFrame(
        {
            "Discount": [0.0, 0.1, 0.3, 0.5],
            "Profit Margin": [10.0, 8.0, -2.0, -15.0],
            "Sales": [100.0, 200.0, 150.0, 80.0],
            "Order ID": ["A", "B", "C", "D"],
        }
    )
    before = frame.copy(deep=True)

    figure = discount_impact(frame)

    pd.testing.assert_frame_equal(frame, before)
    assert len(figure.data) == 1
