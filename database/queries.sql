
-- Total Investment
SELECT SUM(investment_amount) AS total_investment
FROM portfolio;

-- Current Portfolio Value
SELECT 
    SUM(p.units * n.nav) AS current_value
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name;

-- Total Profit
SELECT 
    SUM(p.units * n.nav - p.investment_amount) AS total_profit
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name;

-- Fund-wise Investment
SELECT 
    scheme_name,
    SUM(investment_amount) AS invested
FROM portfolio
GROUP BY scheme_name;

-- Top Performing Funds
SELECT 
    scheme_name,
    SUM(p.units * n.nav - p.investment_amount) AS profit
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name
GROUP BY scheme_name
ORDER BY profit DESC;

-- Ranking Funds
SELECT 
    scheme_name,
    SUM(investment_amount) AS total,
    RANK() OVER (ORDER BY SUM(investment_amount) DESC) AS rank_no
FROM portfolio
GROUP BY scheme_name;

--Latest NAV per Fund
SELECT scheme_name, nav, date
FROM nav_data n1
WHERE date = (
    SELECT MAX(date)
    FROM nav_data n2
    WHERE n1.scheme_name = n2.scheme_name
);
--Portfolio Value Using Latest NAV
SELECT 
    p.scheme_name,
    SUM(p.units * n.nav) AS current_value
FROM portfolio p
JOIN (
    SELECT scheme_name, nav
    FROM nav_data n1
    WHERE date = (
        SELECT MAX(date)
        FROM nav_data n2
        WHERE n1.scheme_name = n2.scheme_name
    )
) n
ON p.scheme_name = n.scheme_name
GROUP BY p.scheme_name;
--Profit % per Fund
SELECT 
    p.scheme_name,
    SUM(p.investment_amount) AS invested,
    SUM(p.units * n.nav) AS current_value,
    ROUND(
        (SUM(p.units * n.nav) - SUM(p.investment_amount)) 
        / SUM(p.investment_amount) * 100, 2
    ) AS profit_percent
FROM portfolio p
JOIN nav_data n
ON p.scheme_name = n.scheme_name
GROUP BY p.scheme_name;

--Rank Funds by Profit
SELECT 
    scheme_name,
    SUM(current_value - investment_amount) AS profit,
    RANK() OVER (ORDER BY SUM(current_value - investment_amount) DESC) AS rank_no
FROM (
    SELECT 
        p.scheme_name,
        p.investment_amount,
        p.units * n.nav AS current_value
    FROM portfolio p
    JOIN nav_data n
    ON p.scheme_name = n.scheme_name
) t
GROUP BY scheme_name;
--Running Total Investment
SELECT 
    scheme_name,
    date_added,
    SUM(investment_amount) OVER (
        PARTITION BY scheme_name 
        ORDER BY date_added
    ) AS running_total
FROM portfolio;

--Monthly Investment Trend
SELECT 
    DATE_FORMAT(date_added, '%Y-%m') AS month,
    SUM(investment_amount) AS total_investment
FROM portfolio
GROUP BY month
ORDER BY month;

--Top 3 Funds by Investment
SELECT 
    scheme_name,
    SUM(investment_amount) AS total
FROM portfolio
GROUP BY scheme_name
ORDER BY total DESC
LIMIT 3;

--Detect Duplicate Investments
SELECT scheme_name, date_added, COUNT(*) as count
FROM portfolio
GROUP BY scheme_name, date_added
HAVING count > 1;

--Funds with Above Average Investment
SELECT scheme_name, SUM(investment_amount) AS total
FROM portfolio
GROUP BY scheme_name
HAVING total > (
    SELECT AVG(total_inv)
    FROM (
        SELECT SUM(investment_amount) AS total_inv
        FROM portfolio
        GROUP BY scheme_name
    ) t
);

--Portfolio Contribution %
SELECT 
    scheme_name,
    SUM(investment_amount) AS invested,
    ROUND(
        SUM(investment_amount) * 100 /
        (SELECT SUM(investment_amount) FROM portfolio),
        2
    ) AS contribution_percent
FROM portfolio
GROUP BY scheme_name;