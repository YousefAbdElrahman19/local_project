-- Create schema
CREATE SCHEMA IF NOT EXISTS staging;

-- Create countries table
CREATE TABLE IF NOT EXISTS staging.countries (
    name VARCHAR(100),
    code CHAR(4),
    capital VARCHAR(100),
    population BIGINT,
    currency VARCHAR(100),
    languages TEXT[]
);