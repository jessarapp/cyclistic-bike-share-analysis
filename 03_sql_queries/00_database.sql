-- =========================================================
-- SETUP: Create Database, Table & Fast Bulk Import
-- =========================================================
CREATE DATABASE IF NOT EXISTS cyclistic_db;
USE cyclistic_db;

DROP TABLE IF EXISTS trips_cleaned;
CREATE TABLE trips_cleaned (
    ride_id VARCHAR(30) PRIMARY KEY,
    rideable_type VARCHAR(30),
    started_at DATETIME,
    ended_at DATETIME,
    start_station_name VARCHAR(150),
    start_station_id VARCHAR(50),
    end_station_name VARCHAR(150),
    end_station_id VARCHAR(50),
    start_lat DECIMAL(10, 6),
    start_lng DECIMAL(10, 6),
    end_lat DECIMAL(10, 6),
    end_lng DECIMAL(10, 6),
    member_casual VARCHAR(20),
    ride_length_sec INT,
    ride_length_min DECIMAL(10, 2),
    day_of_week_num TINYINT,
    day_of_week VARCHAR(15),
    month VARCHAR(7),
    month_name VARCHAR(15),
    hour_of_day TINYINT,
    INDEX idx_member_dow (member_casual, day_of_week_num),
    INDEX idx_member_month (member_casual, month),
    INDEX idx_member_hour (member_casual, hour_of_day)
);