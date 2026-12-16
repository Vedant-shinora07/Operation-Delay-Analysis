import pandas as pd


def delay_group_summary(data, group_col, min_orders=1):
    """
    Generate delay statistics grouped by a selected column.
    """

    result = data.groupby(group_col, dropna=False).agg(
        orders=('order_id', 'count'),
        average_delay_days=('delay_days', 'mean'),
        median_delay_days=('delay_days', 'median'),
        late_order_rate=(
            'delay_days',
            lambda x: (x > 0).mean() * 100
        ),
        on_time_or_early_rate=(
            'delay_days',
            lambda x: (x <= 0).mean() * 100
        )
    ).reset_index()

    return (
        result[result['orders'] >= min_orders]
        .sort_values('average_delay_days', ascending=False)
    )