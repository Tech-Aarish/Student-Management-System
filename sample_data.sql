-- ------------------ Students ------------------
INSERT INTO student (SNAME, SROLL, SSUBJECT) VALUES
('Aarav Sharma', '10255', 'Maths'),
('Rohan Das', '10256', 'Science'),
('Meera Iyer', '10257', 'English'),
('Siddharth Rao', '10258', 'History');

-- ------------------ Attendance ------------------
INSERT INTO Attendance (roll_no, date, status) VALUES
('10255', '2025-09-14', 'Present'),
('10256', '2025-09-14', 'Absent'),
('10257', '2025-09-14', 'Present'),
('10258', '2025-09-14', 'Absent');

-- ------------------ Fees ------------------
INSERT INTO fees (roll_no, amount, status) VALUES
('10255', 5000.00, 'Paid'),
('10256', 5000.00, 'Pending'),
('10257', 5000.00, 'Paid'),
('10258', 5000.00, 'Pending');


-- create table using sql 
-- Tools : Mysql Workbench , VS code for python

-- tables
Attendance
fees 
student

-- database
student_db