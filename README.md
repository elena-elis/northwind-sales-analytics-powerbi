# Northwind Sales Analytics Dashboard

Проект по аналитике продаж на базе учебной базы Northwind: от SQL‑витрин до интерактивного дашборда в Power BI.
О базе данных: https://docs.yugabyte.com/stable/develop/sample-data/northwind/


## Стек

- PostgreSQL + SQL — витрины и подготовка данных.
- Python (Pandas, Matplotlib) — ABC‑анализ, сегментация.
- Power BI + DAX — дашборд и меры.
- Alice AI — помощь в генерации и оптимизации кода (с ручной проверкой).

## Что сделано

✅ **SQL:** витрина `v_northwind_analytics_new` (JOIN заказов, товаров, клиентов, сотрудников).  
✅ **Python:** ABC‑анализ по принципу Парето → сегментация на VIP/Regular → CSV.  
✅ **Power BI:** 3 страницы (Executive Summary, Customer Analysis, Employee Analysis).  

## Инсайты

📉 **Спад в апреле 1998** — аномалия в динамике выручки.  
💰 **20% клиентов = 58,4% выручки** — 17 VIP‑клиентов дают большую часть дохода.

## Роль AI

AI‑ассистент (Alice AI) использовался для прототипирования SQL, DAX и Python‑кода. 
Все решения верифицированы вручную, адаптированы под архитектуру и протестированы.

## Запуск

Просто откройте `powerbi/sales_dashboard.pbix`. Данные уже встроены (Include in file) — графики и меры видны сразу.

Для полного воспроизведения:
1. PostgreSQL + скрипт из `sql/`.
2. Python‑скрипт из `python/` (зависимости — `requirements.txt`).
3. В Power BI — «Обновить все».
