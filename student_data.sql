-- Student data import file for Django (SQLite)
-- Run migrations before importing

INSERT INTO students_student
(full_name, university_id, national_id, mobile, address, date_of_birth, image)
VALUES
(
    'عبدالله محمد ابو شملة',
    '120221627',
    '421114943',
    '0567303328',
    'alshfa',
    '2005-01-01',
    'students/abdullah.png'
);
