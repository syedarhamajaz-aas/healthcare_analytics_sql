/* Core Tables */

CREATE TABLE Departments (
    DepartmentID SERIAL PRIMARY KEY,
    DepartmentName TEXT NOT NULL UNIQUE,
    Location TEXT NOT NULL
);

CREATE TABLE Patients (
    PatientID SERIAL PRIMARY KEY,
    DOB DATE NOT NULL,
    Sex CHAR(1) NOT NULL CHECK (Sex IN ('M','F','X')),
    City TEXT NOT NULL,
    Province TEXT NOT NULL,
    PostalCode TEXT NOT NULL,
    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Providers (
    ProviderID SERIAL PRIMARY KEY,
    DepartmentID INT NOT NULL REFERENCES Departments(DepartmentID),
    ProviderName TEXT NOT NULL,
    Role provider_role NOT NULL,
    HireDate DATE NOT NULL
);

CREATE TABLE Appointments (
    AppointmentID SERIAL PRIMARY KEY,
    PatientID INT NOT NULL REFERENCES Patients(PatientID),
    ProviderID INT NOT NULL REFERENCES Providers(ProviderID),
    AppointmentType appointment_type NOT NULL,
    Status appointment_status NOT NULL,
    ScheduledAt TIMESTAMP NOT NULL,
    CheckInAt TIMESTAMP,
    StartAt TIMESTAMP,
    EndAt TIMESTAMP
);

CREATE TABLE Diagnoses (
    DiagnosisID SERIAL PRIMARY KEY,
    AppointmentID INT NOT NULL REFERENCES Appointments(AppointmentID) ON DELETE CASCADE,
    ICDCode TEXT NOT NULL,
    DiagnosisName TEXT NOT NULL,
    Severity INT NOT NULL CHECK (Severity BETWEEN 1 AND 5),
    IsChronic BOOLEAN NOT NULL,
    IsPrimary BOOLEAN NOT NULL DEFAULT FALSE
);



CREATE TABLE BillingHeader (
    BillID SERIAL PRIMARY KEY,
    AppointmentID INT NOT NULL UNIQUE REFERENCES Appointments(AppointmentID) ON DELETE CASCADE,
    InsuranceType insurance_type NOT NULL,
    PaymentStatus payment_status NOT NULL,
    TotalAmount NUMERIC(10,2) NOT NULL CHECK (TotalAmount >= 0),
    InsuranceCoveredAmount NUMERIC(10,2) NOT NULL CHECK (InsuranceCoveredAmount >= 0),
    PatientPaidAmount NUMERIC(10,2) NOT NULL CHECK (PatientPaidAmount >= 0),
    BilledAt TIMESTAMP NOT NULL
);

CREATE TABLE BillingLine (
    BillLineID SERIAL PRIMARY KEY,
    BillID INT NOT NULL REFERENCES BillingHeader(BillID) ON DELETE CASCADE,
    ServiceCategory appointment_type NOT NULL,
    ServiceCode TEXT NOT NULL,
    Quantity INT NOT NULL CHECK (Quantity > 0),
    UnitPrice NUMERIC(10,2) NOT NULL CHECK (UnitPrice >= 0),
    LineAmount NUMERIC(10,2) NOT NULL CHECK (LineAmount >= 0)
);


/* Enum Types */

CREATE TYPE appointment_status AS ENUM (
    'Scheduled',
    'Completed',
    'Cancelled',
    'NoShow'
);

CREATE TYPE appointment_type AS ENUM (
    'Consultation',
    'Lab',
    'FollowUp'
);

CREATE TYPE provider_role AS ENUM (
    'Physician',
    'Specialist',
    'Technician'
);

CREATE TYPE insurance_type AS ENUM (
    'Provincial',
    'Private',
    'SelfPay'
);

CREATE TYPE payment_status AS ENUM (
    'Paid',
    'Pending',
    'Partial',
    'Denied'
);


/* =========================
   SEED DATA
   ========================= */

INSERT INTO Departments (DepartmentName, Location) VALUES
('General Physician', 'St. John''s, NL'),
('Cardiology', 'St. John''s, NL'),
('Radiology', 'St. John''s, NL'),
('Orthopedics', 'St. John''s, NL'),
('Lab Technicians', 'St. John''s, NL');

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;


