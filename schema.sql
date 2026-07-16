-- ============================================================
-- Library Management System — Database Schema
-- Author: José Henrique Castro
-- Date: 2026-04-17
-- ============================================================

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

-- ------------------------------------------------------------
-- Table: authors
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS authors (
    author_id   INT            AUTO_INCREMENT PRIMARY KEY,
    first_name  VARCHAR(100)   NOT NULL,
    last_name   VARCHAR(100)   NOT NULL,
    nationality VARCHAR(100),
    birth_year  YEAR,
    created_at  TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------
-- Table: books
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS books (
    book_id        INT            AUTO_INCREMENT PRIMARY KEY,
    title          VARCHAR(200)   NOT NULL,
    author_id      INT            NOT NULL,
    genre          VARCHAR(100),
    published_year YEAR,
    isbn           VARCHAR(20)    UNIQUE,
    total_copies   INT            DEFAULT 1,
    created_at     TIMESTAMP      DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_book_author FOREIGN KEY (author_id)
        REFERENCES authors(author_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);

-- ------------------------------------------------------------
-- Table: members
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS members (
    member_id  INT            AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100)   NOT NULL,
    last_name  VARCHAR(100)   NOT NULL,
    email      VARCHAR(150)   UNIQUE NOT NULL,
    phone      VARCHAR(20),
    joined_at  DATE           DEFAULT (CURRENT_DATE),
    active     TINYINT(1)     DEFAULT 1,
    created_at TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------
-- Table: loans
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS loans (
    loan_id      INT       AUTO_INCREMENT PRIMARY KEY,
    book_id      INT       NOT NULL,
    member_id    INT       NOT NULL,
    loan_date    DATE      DEFAULT (CURRENT_DATE),
    due_date     DATE      NOT NULL,
    return_date  DATE,
    returned     TINYINT(1) DEFAULT 0,
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_loan_book   FOREIGN KEY (book_id)
        REFERENCES books(book_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_loan_member FOREIGN KEY (member_id)
        REFERENCES members(member_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
