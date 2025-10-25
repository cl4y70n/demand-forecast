def check_stock_alert(df, threshold=5):
    alerts = []
    for _, row in df.iterrows():
        if row['predicted_demand'] > row['stock_level'] + threshold:
            alerts.append(f"ALERTA: Produto {row['product_id']} pode ficar sem estoque.")
    return alerts