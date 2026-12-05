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

CREATE TABLE xm_data_hourly_per_agent (
    
    record_timestamp TIMESTAMP PRIMARY KEY,
    value NUMERIC(18,10)
);

CREATE TABLE records (
    id_record INT PRIMARY KEY,
    id_service INT NOT NULL REFERENCES services (id_service) ON DELETE CASCADE,
    record_timestamp TIMESTAMP NOT NULL REFERENCES xm_data_hourly_per_agent (record_timestamp)
);

CREATE TABLE consumption (
    id_record INT PRIMARY KEY REFERENCES records (id_record) ON DELETE CASCADE,
    value NUMERIC(14,6) NOT NULL
);

CREATE TABLE injection(
    id_record INT PRIMARY KEY REFERENCES records(id_record) ON DELETE CASCADE,
    value NUMERIC(14,6) NOT NULL
);

CREATE INDEX idx_records_service_time
    ON records (id_service, record_timestamp);

