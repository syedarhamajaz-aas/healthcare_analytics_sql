SELECT COUNT(*) AS patient_count FROM patients;

SELECT COUNT(*) AS provider_count FROM providers;

SELECT COUNT(*) AS appointment_count FROM appointments; 

SELECT COUNT(*)
FROM appointments a
LEFT JOIN patients p ON a.patientid = p.patientid
WHERE p.patientid IS NULL;

SELECT COUNT(*) AS diagnosis_count FROM diagnoses;

SELECT COUNT(*)
FROM diagnoses d
LEFT JOIN appointments a ON d.appointmentid = a.appointmentid
WHERE a.appointmentid IS NULL;

SELECT COUNT(*) AS billing_header_count FROM billingheader;

SELECT COUNT(*) AS billing_line_count FROM billingline;

SELECT COUNT(*)
FROM billingline bl
LEFT JOIN billingheader bh ON bl.billid = bh.billid
WHERE bh.billid IS NULL;

SELECT
  (SELECT COUNT(*) FROM patients)        AS Patients,
  (SELECT COUNT(*) FROM providers)       AS Providers,
  (SELECT COUNT(*) FROM appointments)    AS Appointments,
  (SELECT COUNT(*) FROM diagnoses)       AS Diagnoses,
  (SELECT COUNT(*) FROM billingheader)   AS Billing_Headers,
  (SELECT COUNT(*) FROM billingline)     AS Billing_Lines;
