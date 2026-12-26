-- Hand-written answers for evaluation/sql_questions.csv. Compare the model's rows with these.

-- How many orders are present in the dataset?
SELECT COUNT(*) FROM olist_orders_dataset;

-- How many orders were delivered?
SELECT COUNT(*) FROM olist_orders_dataset WHERE order_status = 'delivered';

-- What are the top 10 product categories by item sales value?
SELECT p.product_category_name, ROUND(SUM(i.price), 2) AS sales
FROM olist_order_items_dataset i
JOIN olist_products_dataset p ON p.product_id = i.product_id
GROUP BY p.product_category_name ORDER BY sales DESC LIMIT 10;

-- Which sellers generated the highest item sales value?
SELECT seller_id, ROUND(SUM(price), 2) AS sales
FROM olist_order_items_dataset
GROUP BY seller_id ORDER BY sales DESC LIMIT 10;

-- What is the average customer review score?
SELECT ROUND(AVG(review_score), 2) FROM olist_order_reviews_dataset;

-- Which payment type is most frequently used?
SELECT payment_type, COUNT(*) AS uses
FROM olist_order_payments_dataset
GROUP BY payment_type ORDER BY uses DESC LIMIT 1;

-- How many orders were placed in each month?
SELECT strftime('%Y-%m', order_purchase_timestamp) AS month, COUNT(*) AS orders
FROM olist_orders_dataset GROUP BY month ORDER BY month;
