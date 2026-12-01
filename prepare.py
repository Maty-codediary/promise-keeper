import pandas as pd
data = pd.read_csv(r'data/archive (6)\olist_orders_dataset.csv')
data['order_status'] = data['order_status'] == 'delivered'
print(data['order_status'].value_counts())