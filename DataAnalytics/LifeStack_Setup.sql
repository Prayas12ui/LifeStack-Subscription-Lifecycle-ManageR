-- 1. Create the Database
CREATE DATABASE LifeStackDB;

GO
USE LifeStackDB;
GO

-- 2. Categories Table (Entertainment, Education, Fitness, etc.)
CREATE TABLE Categories (
    CategoryID INT PRIMARY KEY IDENTITY(1,1),
    CategoryName NVARCHAR(50) NOT NULL
);

-- 3. Subscriptions Table (The core details)
CREATE TABLE Subscriptions (
    SubID INT PRIMARY KEY IDENTITY(1,1),
    ServiceName NVARCHAR(100) NOT NULL,
    CategoryID INT FOREIGN KEY REFERENCES Categories(CategoryID),
    MonthlyCost DECIMAL(10, 2),
    RenewalDate DATE,
    IsAutoRenew BIT DEFAULT 1
);

-- 4. Usage Log (To track how often you use them)
CREATE TABLE UsageLog (
    LogID INT PRIMARY KEY IDENTITY(1,1),
    SubID INT FOREIGN KEY REFERENCES Subscriptions(SubID),
    LastUsedDate DATE,
    RatingOutofFive INT CHECK (RatingOutofFive BETWEEN 1 AND 5)
);
