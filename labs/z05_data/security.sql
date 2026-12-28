CREATE TABLE dbo.Customer (Id int PRIMARY KEY, TenantId int, Email nvarchar(200));
ALTER TABLE dbo.Customer ALTER COLUMN Email ADD MASKED WITH (FUNCTION = 'email()');
