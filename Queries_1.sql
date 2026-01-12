/* Queries for Sanity checks*/
SELECT COUNT(*) AS orphan_appointments
FROM appointments a
LEFT JOIN patients p ON p.patientid = a.patientid
WHERE p.patientid IS NULL;

SELECT COUNT(*) AS orphan_diagnoses
FROM diagnoses d
LEFT JOIN appointments a ON a.appointmentid = d.appointmentid
WHERE a.appointmentid IS NULL;

SELECT COUNT(*) AS orphan_billing_headers
FROM billingheader bh
LEFT JOIN appointments a ON a.appointmentid = bh.appointmentid
WHERE a.appointmentid IS NULL;

SELECT COUNT(*) AS orphan_billing_lines
FROM billingline bl
LEFT JOIN billingheader bh ON bh.billid = bl.billid
WHERE bh.billid IS NULL;

/* Queries for Retrieving Analytical Data */

SELECT diagnosisname, COUNT(*) AS n
FROM diagnoses
GROUP BY diagnosisname
ORDER BY n DESC
LIMIT 10;

SELECT dpt.departmentname, dg.diagnosisname, COUNT(*) AS n
FROM diagnoses dg
JOIN appointments a ON a.appointmentid = dg.appointmentid
JOIN providers pr ON pr.providerid = a.providerid
JOIN departments dpt ON dpt.departmentid = pr.departmentid
WHERE dg.isprimary = TRUE
GROUP BY dpt.departmentname, dg.diagnosisname
ORDER BY dpt.departmentname, n DESC;

SELECT appointmenttype,
AVG(CASE WHEN status = 'NoShow' THEN 1 ELSE 0 END)::numeric(10,3) AS noshow_rate
FROM appointments
GROUP BY appointmenttype
ORDER BY noshow_rate DESC;

SELECT
COUNT(*) AS bills,
SUM(totalamount) AS total_billed,
SUM(insurancecoveredamount) AS insurance_paid,
SUM(patientpaidamount) AS patient_paid
FROM billingheader;
