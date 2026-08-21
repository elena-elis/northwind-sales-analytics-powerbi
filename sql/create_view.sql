CREATE VIEW public.v_northwind_analytics_new AS
SELECT 
    o.order_date,
    EXTRACT(YEAR FROM o.order_date) AS order_year,
    EXTRACT(MONTH FROM o.order_date) AS order_month,
    TO_CHAR(o.order_date, 'YYYY-MM') AS year_month, -- Удобно для графиков
    c.category_name,
    p.product_name,
    od.quantity,
    od.unit_price,
    (od.quantity * od.unit_price * (1 - od.discount)) AS line_revenue, -- Выручка по строке
    o.customer_id,
    cst.company_name AS customer_name,
    e.first_name || ' ' || e.last_name AS employee_name
FROM orders o
JOIN order_details od ON o.order_id = od.order_id
JOIN products p ON od.product_id = p.product_id
JOIN categories c ON p.category_id = c.category_id
JOIN customers cst ON o.customer_id = cst.customer_id
JOIN employees e ON o.employee_id = e.employee_id;
