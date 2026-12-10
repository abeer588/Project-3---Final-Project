-- Run once after setting up empty tables.
USE expense_tracker;
START TRANSACTION;

-- Reuse Abeer's sample categories and expenses from Project 2.
INSERT INTO categories (name)
VALUES ('Entertainment'), ('Medical'), ('Admission');

-- Find each category ID by name when adding its expense.
INSERT INTO expenses (expense_date, category_id, amount, description)
SELECT '2025-11-16', id, 200.00, 'Party' FROM categories WHERE name = 'Entertainment';

INSERT INTO expenses (expense_date, category_id, amount, description)
SELECT '2026-02-12', id, 600.00, 'Medicines' FROM categories WHERE name = 'Medical';

INSERT INTO expenses (expense_date, category_id, amount, description)
SELECT '2026-07-25', id, 2500.00, 'College Admission' FROM categories WHERE name = 'Admission';

COMMIT;
