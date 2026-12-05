CREATE TABLE services (
    id_service    INT PRIMARY KEY,
    id_market     INT NOT NULL,
    cdi           INT ,
    voltage_level INT NOT NULL
);

CREATE TABLE tariffs (
   id_tariff INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
   id_market INT NOT NULL,
   voltage_level INT NOT NULL,
   cdi INT ,
   G  NUMERIC (14,8),
   T  NUMERIC (14,8),
   D  NUMERIC (14,8),
   R  NUMERIC (14,8),
   C  NUMERIC (14,8),
   P  NUMERIC (14,8),
   CU NUMERIC (14,8), 
   UNIQUE NULLS NOT DISTINCT (id_market, voltage_level, cdi)


);