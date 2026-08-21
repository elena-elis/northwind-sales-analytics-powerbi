import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Замени данные на свои (host, user, password, dbname)
from sqlalchemy import create_engine
engine = create_engine('postgresql://postgres:123456@localhost:5432/nordwind_full')

# Загружаем только нужные колонки из нашей VIEW
query = """
SELECT customer_id, customer_name, line_revenue 
FROM public.v_northwind_analytics_new
"""
df = pd.read_sql(query, engine)

# Группируем по клиентам и считаем общую выручку
customer_revenue = df.groupby('customer_name')['line_revenue'].sum().reset_index()
customer_revenue = customer_revenue.sort_values('line_revenue', ascending=False)

# Считаем накопленную долю (кумулятивный процент)
customer_revenue['cumulative_percent'] = customer_revenue['line_revenue'].cumsum() / customer_revenue['line_revenue'].sum() * 100

# Строим график
plt.figure(figsize=(10, 6))
sns.barplot(x='customer_name', y='line_revenue', data=customer_revenue, color='skyblue')
plt.xticks(rotation=90)
plt.title('Выручка по клиентам (для поиска VIP-сегмента)')
plt.tight_layout()
plt.show()

# Вывод в консоль
top_20_percent = len(customer_revenue) * 0.2
print(f"Топ {int(top_20_percent)} клиентов приносят {customer_revenue.iloc[int(top_20_percent)-1]['cumulative_percent']:.1f}% выручки.")

# Проставим метку: если клиент входит в топ-20% по выручке, он VIP
threshold = customer_revenue['cumulative_percent'].iloc[int(len(customer_revenue) * 0.2) - 1]
vip_customers = customer_revenue[customer_revenue['cumulative_percent'] <= threshold]['customer_name'].tolist()

df['client_segment'] = df['customer_name'].apply(lambda x: 'VIP' if x in vip_customers else 'Regular')

# Сохраняем в CSV, который потом подключим к Power BI как дополнительный источник
df.to_csv('northwind_analytics_with_segments.csv', index=False)
