-- Create Portfolio Table
CREATE TABLE IF NOT EXISTS portfolio (
    id INT AUTO_INCREMENT PRIMARY KEY,
    scheme_name TEXT,
    investment_amount FLOAT,
    purchase_nav FLOAT,
    units FLOAT,
    date_added DATE
);

-- Total Investment
SELECT SUM(investment_amount) AS total_investment
FROM portfolio;

-- Current Portfolio Value
SELECT 
    SUM(p.units * n.nav) AS current_value
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name;

-- Profit Calculation
SELECT 
    SUM(p.units * n.nav - p.investment_amount) AS profit
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name;

-- Fund-wise Analysis
SELECT 
    scheme_name,
    SUM(investment_amount) AS invested
FROM portfolio
GROUP BY scheme_name;

-- Ranking Funds
SELECT 
    scheme_name,
    SUM(investment_amount) AS total,
    RANK() OVER (ORDER BY SUM(investment_amount) DESC) AS rank_no
FROM portfolio
GROUP BY scheme_name;