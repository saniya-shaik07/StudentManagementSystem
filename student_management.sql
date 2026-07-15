-- ==========================================================
-- Student Management System
-- Database Setup Script
-- ==========================================================

-- ----------------------------------------------------------
-- Create Database (if it does not already exist)
-- ----------------------------------------------------------
CREATE DATABASE IF NOT EXISTS student_management;

-- ----------------------------------------------------------
-- Select Database
-- ----------------------------------------------------------
USE student_management;

-- ----------------------------------------------------------
-- Delete Existing Students Table (Optional)
-- ----------------------------------------------------------
--  DROP TABLE IF EXISTS students;

-- ----------------------------------------------------------
-- Create Students Table
-- ----------------------------------------------------------
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(20) NOT NULL,
    course VARCHAR(100) NOT NULL,
    phone VARCHAR(15) NOT NULL UNIQUE,
    email VARCHAR(100) UNIQUE,
    address VARCHAR(255),
    year INT,
    semester INT,
    marks INT,
    cgpa DECIMAL(3,2)
);
-- ----------------------------------------------------------
-- Insert Sample Student Records
-- ----------------------------------------------------------
INSERT INTO students
(name, age, gender, course, phone, email, address, year, semester, marks, cgpa)
VALUES
('Riya',   20, 'Female', 'CSE',  '9876543210', 'riya@gmail.com',   'Hyderabad',  2, 3, 88, 8.75),
('Ram',    21, 'Male',   'EEE',  '9876543211', 'ram11@gmail.com',    'Vijayawada', 3, 5, 79, 7.90),
('Rahul',  22, 'Male',   'AIDS', '9876543212', 'rahul@gmail.com',  'Guntur',     4, 7, 91, 9.10),
('Robert', 20, 'Male',   'CSE',  '9876543213', 'robert@gmail.com', 'Tenali',     2, 4, 85, 8.45),
('Priya',  19, 'Female', 'AIML', '9876543214', 'priya@gmail.com',  'Nellore',    1, 2, 95, 9.50);


-- ==========================
-- Complete Records (15)
-- ==========================

INSERT INTO students (name, age, gender, course, phone, email, address, year, semester, marks, cgpa) VALUES
('Kiran',20,'Male','CSE','9000000001','kiran1@gmail.com','Hyderabad',2,4,84,8.40),
('Divya',19,'Female','AIML','9000000002','divya2@gmail.com','Vijayawada',1,2,91,9.10),
('Arun',21,'Male','IT','9000000003','arun3@gmail.com','Guntur',3,5,78,7.80),
('Keerthi',20,'Female','ECE','9000000004','keerthi4@gmail.com','Tenali',2,3,88,8.80),
('Vamsi',22,'Male','AIDS','9000000005','vamsi5@gmail.com','Ongole',4,7,93,9.30),
('Harika',21,'Female','CSE','9000000006','harika6@gmail.com','Vizag',3,6,89,8.90),
('Lokesh',20,'Male','EEE','9000000007','lokesh7@gmail.com','Nellore',2,4,75,7.50),
('Bhavya',19,'Female','CSE','9000000008','bhavya8@gmail.com','Kakinada',1,2,94,9.40),
('Surya',22,'Male','IT','9000000009','surya9@gmail.com','Eluru',4,8,81,8.10),
('Lavanya',21,'Female','AIML','9000000010','lavanya10@gmail.com','Rajahmundry',3,5,90,9.00),
('Ajay',20,'Male','CSE','9000000011','ajay11@gmail.com','Guntur',2,3,86,8.60),
('Nikhil',22,'Male','ECE','9000000012','nikhil12@gmail.com','Hyderabad',4,7,83,8.30),
('Sowmya',19,'Female','IT','9000000013','sowmya13@gmail.com','Vijayawada',1,1,95,9.60),
('Praneeth',21,'Male','CSE','9000000014','praneeth14@gmail.com','Tenali',3,6,88,8.80),
('Monika',20,'Female','AIDS','9000000015','monika15@gmail.com','Guntur',2,4,92,9.20);

-- ==========================
-- Missing Email (8)
-- ==========================

INSERT INTO students VALUES
(NULL,'Rakesh',21,'Male','CSE','9000000016',NULL,'Hyderabad',3,5,82,8.20),
(NULL,'Deepika',20,'Female','IT','9000000017',NULL,'Vijayawada',2,4,89,8.90),
(NULL,'Manoj',22,'Male','EEE','9000000018',NULL,'Guntur',4,7,76,7.60),
(NULL,'Aishwarya',19,'Female','AIML','9000000019',NULL,'Vizag',1,2,91,9.10),
(NULL,'Tarun',21,'Male','CSE','9000000020',NULL,'Nellore',3,5,84,8.40),
(NULL,'Swathi',20,'Female','ECE','9000000021',NULL,'Tenali',2,4,87,8.70),
(NULL,'Abhishek',22,'Male','IT','9000000022',NULL,'Eluru',4,8,80,8.00),
(NULL,'Pallavi',19,'Female','AIDS','9000000023',NULL,'Kakinada',1,1,93,9.30);

-- ==========================
-- Missing Address (5)
-- ==========================

INSERT INTO students VALUES
(NULL,'Chaitanya',20,'Male','CSE','9000000024','chaitanya24@gmail.com',NULL,2,3,85,8.50),
(NULL,'Meghana',21,'Female','IT','9000000025','meghana25@gmail.com',NULL,3,6,90,9.00),
(NULL,'Ashok',22,'Male','EEE','9000000026','ashok26@gmail.com',NULL,4,8,79,7.90),
(NULL,'Reshma',20,'Female','AIML','9000000027','reshma27@gmail.com',NULL,2,4,94,9.40),
(NULL,'Gopi',19,'Male','CSE','9000000028','gopi28@gmail.com',NULL,1,2,81,8.10);

-- ==========================
-- Missing Year & Semester (4)
-- ==========================

INSERT INTO students VALUES
(NULL,'Naveen',21,'Male','ECE','9000000029','naveen29@gmail.com','Hyderabad',NULL,NULL,83,8.30),
(NULL,'Kavya',20,'Female','CSE','9000000030','kavya30@gmail.com','Guntur',NULL,NULL,96,9.80),
(NULL,'Yash',22,'Male','IT','9000000031','yash31@gmail.com','Vijayawada',NULL,NULL,78,7.80),
(NULL,'Anusha',19,'Female','AIDS','9000000032','anusha32@gmail.com','Tenali',NULL,NULL,92,9.20);

-- ==========================
-- Missing Marks & CGPA (3)
-- ==========================

INSERT INTO students VALUES
(NULL,'Varun',20,'Male','CSE','9000000033','varun33@gmail.com','Vizag',2,3,NULL,NULL),
(NULL,'Sneha',21,'Female','ECE','9000000034','sneha34@gmail.com','Nellore',3,5,NULL,NULL),
(NULL,'Harish',22,'Male','IT','9000000035','harish35@gmail.com','Eluru',4,7,NULL,NULL);

-- ==========================
-- Multiple Missing Fields (2)
-- ==========================

INSERT INTO students VALUES
(NULL,'Pavan',20,'Male','CSE','9000000036',NULL,NULL,NULL,NULL,NULL,NULL),
(NULL,'Tejaswini',19,'Female','AIML','9000000037',NULL,NULL,1,NULL,NULL,NULL);

-- ----------------------------------------------------------
-- View All Students
-- ----------------------------------------------------------
SELECT * FROM students;

-- ----------------------------------------------------------
-- Count Total Students
-- ----------------------------------------------------------
SELECT COUNT(*) AS total_students
FROM students;

-- ----------------------------------------------------------
-- Search Student by ID
-- ----------------------------------------------------------
SELECT *
FROM students
WHERE id = 1;

-- ----------------------------------------------------------
-- Search Student by Name
-- ----------------------------------------------------------
SELECT *
FROM students
WHERE name LIKE '%Riya%';

-- ----------------------------------------------------------
-- View Students by Course
-- ----------------------------------------------------------
SELECT *
FROM students
WHERE course = 'CSE';

-- ----------------------------------------------------------
-- Update Student Details
-- ----------------------------------------------------------
UPDATE students
SET
    name = 'Riya Sharma',
    age = 21,
    gender = 'Female',
    course = 'ECE',
    phone = '9999999999',
    email = 'riyasharma@gmail.com',
    address = 'Hyderabad',
    year = 3,
    semester = 5,
    marks = 92,
    cgpa = 9.25
WHERE id = 1;

-- ----------------------------------------------------------
-- Delete Student
-- ----------------------------------------------------------
DELETE FROM students
WHERE id = 5;

-- ----------------------------------------------------------
-- View Updated Records
-- ----------------------------------------------------------
SELECT * FROM students;

-- ----------------------------------------------------------
-- View Students with Missing Details
-- ----------------------------------------------------------
SELECT *
FROM students
WHERE email IS NULL
   OR address IS NULL
   OR year IS NULL
   OR semester IS NULL;

-- ----------------------------------------------------------
-- Display Table Structure
-- ----------------------------------------------------------
DESCRIBE students;

-- ----------------------------------------------------------
-- Display All Tables
-- ----------------------------------------------------------
SHOW TABLES;