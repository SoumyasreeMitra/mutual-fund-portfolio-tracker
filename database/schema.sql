-- ===============================
-- DATABASE SCHEMA
-- ===============================

-- NAV Data Table
CREATE TABLE IF NOT EXISTS nav_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    scheme_name TEXT,
    nav FLOAT,
    date DATE
);

-- Portfolio Table
CREATE TABLE IF NOT EXISTS portfolio (
    id INT AUTO_INCREMENT PRIMARY KEY,
    scheme_name TEXT,
    investment_amount FLOAT,
    purchase_nav FLOAT,
    units FLOAT,
    date_added DATE
);