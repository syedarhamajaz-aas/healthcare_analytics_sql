from __future__ import annotations

import csv
import os
import random
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple

random.seed(42)

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"


DEPARTMENTS: List[Tuple[int, str]] = [
    (1, "General Physician"),
    (2, "Cardiology"),
    (3, "Radiology"),
    (4, "Orthopedics"),
    (5, "Lab Technicians"),
]

ROLE_BY_DEPT: Dict[int, str] = {
    1: "Physician",
    2: "Specialist",
    3: "Specialist",
    4: "Specialist",
    5: "Technician",
}

APPT_TYPES = ["Consultation", "Lab", "FollowUp"]
APPT_STATUS = ["Scheduled", "Completed", "Cancelled", "NoShow"]

INS_TYPES = ["Provincial", "Private", "SelfPay"]
PAY_STATUS = ["Paid", "Pending", "Partial", "Denied"]

CITY = "St. John's"
PROVINCE = "Newfoundland and Labrador"

POSTAL_PREFIXES = ["A1A", "A1B", "A1C", "A1E", "A1G", "A1H", "A1K", "A1L", "A1M", "A1N", "A1S"]
ICD_POOL = [
    ("I10", "Essential (primary) hypertension", True),
    ("E11", "Type 2 diabetes mellitus", True),
    ("J06", "Acute upper respiratory infection", False),
    ("M54", "Low back pain", False),
    ("I20", "Angina pectoris", True),
    ("E78", "Disorders of lipoprotein metabolism", True),
    ("S93", "Sprain of ankle", False),
    ("J45", "Asthma", True),
    ("R07", "Chest pain", False),
    ("Z00", "General medical exam", False),
]

SERVICE_CODES = {
    "Consultation": [("CON001", 90.00), ("CON002", 120.00), ("CON003", 150.00)],
    "Lab": [("LAB001", 35.00), ("LAB002", 55.00), ("LAB003", 80.00), ("LAB004", 110.00)],
    "FollowUp": [("FUP001", 60.00), ("FUP002", 75.00), ("FUP003", 95.00)],
}


def ensure_dirs() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def rand_date(start: date, end: date) -> date:
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


def postal_code_stjohns() -> str:
    prefix = random.choice(POSTAL_PREFIXES)
    digits = "0123456789"
    letters = "ABCEGHJKLMNPRSTVXY"
    return f"{prefix} {random.choice(digits)}{random.choice(letters)}{random.choice(digits)}"


def weighted_choice(items: List[str], weights: List[float]) -> str:
    return random.choices(items, weights=weights, k=1)[0]


def clinic_datetime_within_last_12_months() -> datetime:
    now = datetime.now()
    start = now - timedelta(days=365)

    while True:
        d = start + timedelta(days=random.randint(0, 365))
        if d.weekday() >= 5:
            continue

        hour = random.choice([9, 10, 11, 13, 14, 15, 16])
        minute = random.choice([0, 15, 30, 45])
        return datetime(d.year, d.month, d.day, hour, minute, 0)


def appt_duration_minutes(appt_type: str) -> int:
    if appt_type == "Consultation":
        return random.choice([20, 30, 40])
    if appt_type == "FollowUp":
        return random.choice([10, 15, 20])
    return random.choice([10, 15, 20])


def money_round(x: float) -> float:
    return round(x + 1e-9, 2)


@dataclass
class PatientRow:
    PatientID: int
    DOB: str
    Sex: str
    City: str
    Province: str
    PostalCode: str
    CreatedAt: str


@dataclass
class ProviderRow:
    ProviderID: int
    DepartmentID: int
    ProviderName: str
    Role: str
    HireDate: str


def generate_patients(n: int = 200) -> List[PatientRow]:
    rows: List[PatientRow] = []
    today = date.today()
    for pid in range(1, n + 1):
        dob = rand_date(date(today.year - 80, 1, 1), date(today.year - 18, 12, 31))
        sex = random.choice(["M", "F"])
        created_at = datetime.now() - timedelta(days=random.randint(0, 365 * 3))
        rows.append(
            PatientRow(
                PatientID=pid,
                DOB=dob.isoformat(),
                Sex=sex,
                City=CITY,
                Province=PROVINCE,
                PostalCode=postal_code_stjohns(),
                CreatedAt=created_at.replace(microsecond=0).isoformat(sep=" "),
            )
        )
    return rows


def generate_providers(n: int = 15) -> List[ProviderRow]:
    first_names = ["Aiden", "Noah", "Liam", "Emma", "Olivia", "Ava", "Mia", "Amelia", "Lucas", "Ethan", "Sofia", "Chloe"]
    last_names = ["Bishop", "Walsh", "Sullivan", "Power", "Collins", "Nash", "Kelly", "Carey", "Hogan", "Fitzgerald"]

    rows: List[ProviderRow] = []
    for prid in range(1, n + 1):
        dept_id = random.choice([d[0] for d in DEPARTMENTS])
        role = ROLE_BY_DEPT[dept_id]
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        hire = rand_date(date.today().replace(year=date.today().year - 15), date.today().replace(year=date.today().year - 1))
        rows.append(
            ProviderRow(
                ProviderID=prid,
                DepartmentID=dept_id,
                ProviderName=name,
                Role=role,
                HireDate=hire.isoformat(),
            )
        )
    return rows


def generate_appointments(
    n: int,
    patient_count: int,
    providers: List[ProviderRow],
    messy_rate: float = 0.01,
) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    provider_ids = [p.ProviderID for p in providers]

    for aid in range(1, n + 1):
        patient_id = random.randint(1, patient_count)
        provider_id = random.choice(provider_ids)

        appt_type = weighted_choice(APPT_TYPES, [0.55, 0.20, 0.25])
        status = weighted_choice(APPT_STATUS, [0.18, 0.70, 0.08, 0.04])

        scheduled = clinic_datetime_within_last_12_months()

        checkin = ""
        start = ""
        end = ""

        if status == "Completed":
            checkin_dt = scheduled + timedelta(minutes=random.randint(0, 20))
            start_dt = checkin_dt + timedelta(minutes=random.randint(0, 25))
            dur = appt_duration_minutes(appt_type)
            end_dt = start_dt + timedelta(minutes=dur)

            if random.random() < messy_rate:
                messy_case = random.choice(["missing_start", "end_before_start", "checkin_after_start"])
                if messy_case == "missing_start":
                    start_dt = None
                elif messy_case == "end_before_start":
                    end_dt = start_dt - timedelta(minutes=random.randint(1, 10))
                elif messy_case == "checkin_after_start":
                    checkin_dt = start_dt + timedelta(minutes=random.randint(1, 10))

            checkin = checkin_dt.replace(microsecond=0).isoformat(sep=" ")
            start = "" if start_dt is None else start_dt.replace(microsecond=0).isoformat(sep=" ")
            end = end_dt.replace(microsecond=0).isoformat(sep=" ")

        rows.append(
            {
                "AppointmentID": str(aid),
                "PatientID": str(patient_id),
                "ProviderID": str(provider_id),
                "AppointmentType": appt_type,
                "Status": status,
                "ScheduledAt": scheduled.replace(microsecond=0).isoformat(sep=" "),
                "CheckInAt": checkin,
                "StartAt": start,
                "EndAt": end,
            }
        )

    return rows


def generate_diagnoses(
    appointments: List[Dict[str, str]],
    target_count: int = 2200,
) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    did = 1

    appt_ids = [int(a["AppointmentID"]) for a in appointments]
    random.shuffle(appt_ids)

    while len(rows) < target_count:
        appt_id = appt_ids[len(rows) % len(appt_ids)]

        num_dx = random.choices([1, 2, 3], weights=[0.70, 0.25, 0.05], k=1)[0]

        chosen = random.sample(ICD_POOL, k=min(num_dx, len(ICD_POOL)))

        primary_index = 0
        for i, (icd, name, chronic) in enumerate(chosen):
            rows.append(
                {
                    "DiagnosisID": str(did),
                    "AppointmentID": str(appt_id),
                    "ICDCode": icd,
                    "DiagnosisName": name,
                    "Severity": str(random.randint(1, 5)),
                    "IsChronic": "true" if chronic else "false",
                    "IsPrimary": "true" if i == primary_index else "false",
                }
            )
            did += 1
            if len(rows) >= target_count:
                break

    return rows


def build_bill_lines_for_appt(appt_type: str) -> List[Tuple[str, int, float, float]]:
    codes = SERVICE_CODES[appt_type]
    num_lines = random.choices([1, 2, 3], weights=[0.60, 0.30, 0.10], k=1)[0]

    selected = random.sample(codes, k=min(num_lines, len(codes)))
    lines: List[Tuple[str, int, float, float]] = []

    for code, base_price in selected:
        qty = 1
        if appt_type == "Lab":
            qty = random.choice([1, 1, 2, 3])
        unit_price = money_round(base_price * random.uniform(0.95, 1.10))
        amount = money_round(qty * unit_price)
        lines.append((code, qty, unit_price, amount))

    return lines


def coverage_split(total: float, ins_type: str, pay_status: str) -> Tuple[float, float]:
    if ins_type == "SelfPay":
        insurance = 0.0
        if pay_status == "Denied":
            patient = money_round(total * random.choice([0.0, 0.25, 0.50]))
        elif pay_status == "Partial":
            patient = money_round(total * random.uniform(0.30, 0.80))
        elif pay_status == "Pending":
            patient = money_round(total * random.uniform(0.0, 0.40))
        else:
            patient = total
        return insurance, patient

    if ins_type == "Provincial":
        base_cov = random.uniform(0.75, 0.95)
    else:
        base_cov = random.uniform(0.50, 0.85)

    insurance_full = money_round(total * base_cov)

    if pay_status == "Denied":
        return 0.0, money_round(total * random.choice([0.0, 0.25]))
    if pay_status == "Pending":
        return insurance_full, money_round(total * random.uniform(0.0, 0.30))
    if pay_status == "Partial":
        patient = money_round(total * random.uniform(0.10, 0.50))
        return insurance_full, patient

    patient = money_round(max(total - insurance_full, 0.0))
    return insurance_full, patient


def generate_billing(
    appointments: List[Dict[str, str]],
) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    headers: List[Dict[str, str]] = []
    lines_out: List[Dict[str, str]] = []

    bill_id = 1
    bill_line_id = 1

    for appt in appointments:
        appt_id = int(appt["AppointmentID"])
        appt_type = appt["AppointmentType"]
        status = appt["Status"]

        if status == "Cancelled":
            continue

        ins_type = weighted_choice(INS_TYPES, [0.70, 0.20, 0.10])
        pay_status = weighted_choice(PAY_STATUS, [0.65, 0.18, 0.12, 0.05])

        bill_lines = build_bill_lines_for_appt(appt_type)
        total = money_round(sum(x[3] for x in bill_lines))

        insurance_amt, patient_amt = coverage_split(total, ins_type, pay_status)

        if pay_status == "Paid":
            if ins_type == "SelfPay":
                insurance_amt = 0.0
                patient_amt = total
            else:
                if insurance_amt + patient_amt != total:
                    patient_amt = money_round(total - insurance_amt)

        billed_at = appt["ScheduledAt"]
        if appt["Status"] == "Completed" and appt["EndAt"]:
            billed_at = appt["EndAt"]

        headers.append(
            {
                "BillID": str(bill_id),
                "AppointmentID": str(appt_id),
                "InsuranceType": ins_type,
                "PaymentStatus": pay_status,
                "TotalAmount": f"{total:.2f}",
                "InsuranceCoveredAmount": f"{insurance_amt:.2f}",
                "PatientPaidAmount": f"{patient_amt:.2f}",
                "BilledAt": billed_at,
            }
        )

        for code, qty, unit_price, amount in bill_lines:
            lines_out.append(
                {
                    "BillLineID": str(bill_line_id),
                    "BillID": str(bill_id),
                    "ServiceCategory": appt_type,
                    "ServiceCode": code,
                    "Quantity": str(qty),
                    "UnitPrice": f"{unit_price:.2f}",
                    "LineAmount": f"{amount:.2f}",
                }
            )
            bill_line_id += 1

        bill_id += 1

    return headers, lines_out


def write_csv(path: Path, fieldnames: List[str], rows: List[Dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    ensure_dirs()

    patients = generate_patients(200)
    providers = generate_providers(15)
    appointments = generate_appointments(1500, 200, providers, messy_rate=0.01)
    diagnoses = generate_diagnoses(appointments, target_count=2200)
    billing_headers, billing_lines = generate_billing(appointments)

    patients_rows = [p.__dict__ for p in patients]
    providers_rows = [p.__dict__ for p in providers]

    write_csv(
        DATA_DIR / "patients.csv",
        ["PatientID", "DOB", "Sex", "City", "Province", "PostalCode", "CreatedAt"],
        patients_rows,
    )

    write_csv(
        DATA_DIR / "providers.csv",
        ["ProviderID", "DepartmentID", "ProviderName", "Role", "HireDate"],
        providers_rows,
    )

    write_csv(
        DATA_DIR / "appointments.csv",
        ["AppointmentID", "PatientID", "ProviderID", "AppointmentType", "Status", "ScheduledAt", "CheckInAt", "StartAt", "EndAt"],
        appointments,
    )

    write_csv(
        DATA_DIR / "diagnoses.csv",
        ["DiagnosisID", "AppointmentID", "ICDCode", "DiagnosisName", "Severity", "IsChronic", "IsPrimary"],
        diagnoses,
    )

    write_csv(
        DATA_DIR / "billing_header.csv",
        ["BillID", "AppointmentID", "InsuranceType", "PaymentStatus", "TotalAmount", "InsuranceCoveredAmount", "PatientPaidAmount", "BilledAt"],
        billing_headers,
    )

    write_csv(
        DATA_DIR / "billing_line.csv",
        ["BillLineID", "BillID", "ServiceCategory", "ServiceCode", "Quantity", "UnitPrice", "LineAmount"],
        billing_lines,
    )

    print("Generated CSV files in:", str(DATA_DIR))
    print("patients:", len(patients_rows))
    print("providers:", len(providers_rows))
    print("appointments:", len(appointments))
    print("diagnoses:", len(diagnoses))
    print("billing_header:", len(billing_headers))
    print("billing_line:", len(billing_lines))


if __name__ == "__main__":
    main()
