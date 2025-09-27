CREATE DATABASE IF NOT EXISTS `Classroom`;
USE `Classroom`;

CREATE TABLE IF NOT EXISTS `Teachers` (
  `dni` INT PRIMARY KEY,
  `email` VARCHAR(255),
  `password` VARCHAR(255),
  `name` VARCHAR(255),
  `last_name` VARCHAR(255),
  `phone` INT,
  `subject` VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS `Students` (
  `dni` INT PRIMARY KEY,
  `email` VARCHAR(255),
  `password` VARCHAR(255),
  `name` VARCHAR(255),
  `last_name` VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS `Subject` (
  `id` INT PRIMARY KEY AUTO_INCREMENT,
  `name` VARCHAR(255),
  `dni_teacher` INT,
  FOREIGN KEY (`dni_teacher`) REFERENCES `Teachers` (`dni`)
);

CREATE TABLE IF NOT EXISTS `Class` (
  `number_classroom` INT PRIMARY KEY,
  `teacher_dni` INT,
  `students_quantity` INT,
  `subject_id` INT,
  FOREIGN KEY (`teacher_dni`) REFERENCES `Teachers` (`dni`),
  FOREIGN KEY (`subject_id`) REFERENCES `Subject` (`id`)
);

CREATE TABLE IF NOT EXISTS `Subject_Students` (
  `subject_id` INT,
  `student_dni` INT,
  PRIMARY KEY (`subject_id`, `student_dni`),
  FOREIGN KEY (`subject_id`) REFERENCES `Subject` (`id`),
  FOREIGN KEY (`student_dni`) REFERENCES `Students` (`dni`)
);
