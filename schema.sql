CREATE DATABASE IF NOT EXISTS nyaay;
USE nyaay;

-- USERS TABLE
CREATE TABLE User (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    user_type VARCHAR(50),
    email_id VARCHAR(100)
);

-- CASES TABLE
CREATE TABLE CaseInfo (
    case_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    fight_id INT,
    files TEXT,
    status VARCHAR(50),
    description TEXT,
    FOREIGN KEY (user_id) REFERENCES User(user_id)
);

-- QUERIES TABLE
CREATE TABLE Query (
    query_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    response_id INT,
    query_text TEXT,
    query_date DATE,
    authority VARCHAR(100),
    FOREIGN KEY (user_id) REFERENCES User(user_id)
);

-- RESPONSES TABLE
CREATE TABLE Response (
    response_id INT AUTO_INCREMENT PRIMARY KEY,
    query_id INT,
    section_no VARCHAR(50),
    response_text TEXT,
    response_date DATE,
    law_id INT,
    FOREIGN KEY (query_id) REFERENCES Query(query_id)
);

-- LAWS TABLE
CREATE TABLE Law (
    law_id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100),
    description TEXT,
    penalty TEXT
);

-- FINES TABLE
CREATE TABLE Fine (
    fine_id INT AUTO_INCREMENT PRIMARY KEY,
    law_id INT,
    amount DECIMAL(10,2),
    payment_method VARCHAR(50),
    FOREIGN KEY (law_id) REFERENCES Law(law_id)
);

-- RIGHTS TABLE
CREATE TABLE Rights (
    rights_id INT AUTO_INCREMENT PRIMARY KEY,
    law_id INT,
    description TEXT,
    FOREIGN KEY (law_id) REFERENCES Law(law_id)
);

