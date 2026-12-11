-- ============================================================
-- Library Management System — CRUD Queries & Reports
-- Author: José Henrique Castro
-- Date: 2026-04-17
-- ============================================================

USE library_db;

-- ------------------------------------------------------------
-- INSERT — Sample Data
-- ------------------------------------------------------------

INSERT INTO authors (first_name, last_name, nationality, birth_year) VALUES
    ('George',    'Orwell',       'British',    1903),
    ('Fyodor',    'Dostoevsky',   'Russian',    1821),
    ('Gabriel',   'Garcia Marquez','Colombian', 1927),
    ('Machado',   'de Assis',     'Brazilian',  1839);

INSERT INTO books (title, author_id, genre, published_year, isbn, total_copies) VALUES
    ('1984',                              1, 'Dystopian Fiction', 1949, '978-0451524935', 3),
    ('Animal Farm',                       1, 'Political Satire',  1945, '978-0451526342', 2),
    ('Crime and Punishment',              2, 'Psychological Fiction', 1866, '978-0143107637', 2),
    ('One Hundred Years of Solitude',     3, 'Magical Realism',   1967, '978-0060883287', 4),
    ('Dom Casmurro',                      4, 'Realism',           1899, '978-8535910728', 3);

INSERT INTO members (first_name, last_name, email, phone) VALUES
    ('Ana',    'Souza',    'ana.souza@email.com',    '(62) 99100-1111'),
    ('Carlos', 'Lima',     'carlos.lima@email.com',  '(62) 99200-2222'),
    ('Beatriz','Ferreira', 'bea.ferreira@email.com', '(62) 99300-3333');

INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES
    (1, 1, '2026-04-01', '2026-04-15'),
    (3, 2, '2026-04-10', '2026-04-24'),
    (5, 3, '2026-04-14', '2026-04-28');

-- ------------------------------------------------------------
-- SELECT — Basic Queries
-- ------------------------------------------------------------

-- All books with their authors
SELECT
    b.book_id,
    b.title,
    CONCAT(a.first_name, ' ', a.last_name) AS author_name,
    b.genre,
    b.published_year,
    b.total_copies
FROM books b
INNER JOIN authors a ON b.author_id = a.author_id
ORDER BY b.title;

-- Active loans with member and book info
SELECT
    l.loan_id,
    CONCAT(m.first_name, ' ', m.last_name) AS member_name,
    b.title                                AS book_title,
    l.loan_date,
    l.due_date,
    l.returned
FROM loans l
INNER JOIN members m ON l.member_id = m.member_id
INNER JOIN books   b ON l.book_id   = b.book_id
WHERE l.returned = 0
ORDER BY l.due_date;

-- Overdue loans
SELECT
    CONCAT(m.first_name, ' ', m.last_name) AS member_name,
    m.email,
    b.title                                AS book_title,
    l.due_date,
    DATEDIFF(CURRENT_DATE, l.due_date)     AS days_overdue
FROM loans l
INNER JOIN members m ON l.member_id = m.member_id
INNER JOIN books   b ON l.book_id   = b.book_id
WHERE l.returned = 0
  AND l.due_date < CURRENT_DATE
ORDER BY days_overdue DESC;

-- ------------------------------------------------------------
-- UPDATE
-- ------------------------------------------------------------

-- Mark a loan as returned
UPDATE loans
SET returned    = 1,
    return_date = CURRENT_DATE
WHERE loan_id = 1;

-- ------------------------------------------------------------
-- AGGREGATE — Data Analysis
-- ------------------------------------------------------------

-- Most loaned books
SELECT
    b.title,
    COUNT(l.loan_id) AS total_loans
FROM loans l
INNER JOIN books b ON l.book_id = b.book_id
GROUP BY b.book_id, b.title
ORDER BY total_loans DESC;

-- Books per genre
SELECT
    genre,
    COUNT(*) AS total_books
FROM books
GROUP BY genre
ORDER BY total_books DESC;

-- Members with most loans
SELECT
    CONCAT(m.first_name, ' ', m.last_name) AS member_name,
    COUNT(l.loan_id)                       AS total_loans
FROM members m
LEFT JOIN loans l ON m.member_id = l.member_id
GROUP BY m.member_id
ORDER BY total_loans DESC;
