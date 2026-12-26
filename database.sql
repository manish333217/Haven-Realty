-- Step 1: Create the Real Estate database.
CREATE DATABASE IF NOT EXISTS realestate_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;


-- Step 2: Create the application database user.
-- Replace the example password with your own strong password.

CREATE USER IF NOT EXISTS 'realestate_user'@'localhost'
    IDENTIFIED BY 'replace_with_a_strong_password';

CREATE USER IF NOT EXISTS 'realestate_user'@'127.0.0.1'
    IDENTIFIED BY 'replace_with_a_strong_password';


-- Step 3: Grant database permissions.
GRANT ALL PRIVILEGES ON realestate_db.*
    TO 'realestate_user'@'localhost';

GRANT ALL PRIVILEGES ON realestate_db.*
    TO 'realestate_user'@'127.0.0.1';


-- Step 4: Refresh MySQL privileges.
FLUSH PRIVILEGES;


-- Step 5: Django will create the application tables
-- automatically using its migration system.
--
-- Run these commands from the VS Code terminal:
-- python manage.py makemigrations
-- python manage.py migrate