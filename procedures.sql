-- ============================================================
-- Library Management System — Stored Procedures & Functions
-- Author: José Henrique Castro
-- Date: 2026-04-17
-- ============================================================

USE library_db;

DELIMITER $$

-- ------------------------------------------------------------
-- Procedure: loan_book
-- Registers a new book loan for a member
-- ------------------------------------------------------------
CREATE PROCEDURE loan_book(
    IN p_book_id   INT,
    IN p_member_id INT,
    IN p_loan_days INT
)
BEGIN
    DECLARE v_available INT;

    -- Check available copies
    SELECT total_copies - (
        SELECT COUNT(*) FROM loans
        WHERE book_id = p_book_id AND returned = 0
    ) INTO v_available
    FROM books
    WHERE book_id = p_book_id;

    IF v_available <= 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'No copies available for this book.';
    ELSE
        INSERT INTO loans (book_id, member_id, loan_date, due_date)
        VALUES (
            p_book_id,
            p_member_id,
            CURRENT_DATE,
            DATE_ADD(CURRENT_DATE, INTERVAL p_loan_days DAY)
        );
        SELECT 'Loan registered successfully.' AS message;
    END IF;
END$$

-- ------------------------------------------------------------
-- Procedure: return_book
-- Marks a loan as returned
-- ------------------------------------------------------------
CREATE PROCEDURE return_book(
    IN p_loan_id INT
)
BEGIN
    DECLARE v_returned TINYINT;

    SELECT returned INTO v_returned
    FROM loans
    WHERE loan_id = p_loan_id;

    IF v_returned = 1 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'This loan has already been returned.';
    ELSE
        UPDATE loans
        SET returned    = 1,
            return_date = CURRENT_DATE
        WHERE loan_id = p_loan_id;
        SELECT 'Book returned successfully.' AS message;
    END IF;
END$$

-- ------------------------------------------------------------
-- Function: get_available_copies
-- Returns the number of available copies for a given book
-- ------------------------------------------------------------
CREATE FUNCTION get_available_copies(
    p_book_id INT
)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE v_total    INT;
    DECLARE v_on_loan  INT;

    SELECT total_copies INTO v_total
    FROM books
    WHERE book_id = p_book_id;

    SELECT COUNT(*) INTO v_on_loan
    FROM loans
    WHERE book_id = p_book_id AND returned = 0;

    RETURN v_total - v_on_loan;
END$$

DELIMITER ;

-- ------------------------------------------------------------
-- Usage Examples
-- ------------------------------------------------------------

-- Register a new loan (book 2, member 1, 14 days)
CALL loan_book(2, 1, 14);

-- Return a loan
CALL return_book(2);

-- Check available copies
SELECT get_available_copies(1) AS available_copies;
