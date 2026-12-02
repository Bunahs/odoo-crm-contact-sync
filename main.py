
from app.odoo_client import OdooClient


def get_lead_input():
    print("\n===== NHAP THONG TIN LEAD =====")

    name = input("Ten Lead: ").strip()
    contact_name = input("Ten nguoi lien he: ").strip()
    phone = input("So dien thoai: ").strip()
    email = input("Email: ").strip()
    event = input("Ten su kien: ").strip()
    event_location = input("Dia diem su kien: ").strip()

    return {
        "name": name,
        "contact_name": contact_name,
        "phone": phone,
        "email_from": email,
        "event": event,
        "event_location": event_location,
    }

import re



import re


def validate_lead_data(lead_data):
    errors = []

    if len(lead_data["name"].strip()) < 2:
        errors.append("Ten Lead phai co it nhat 2 ky tu.")

    if len(lead_data["contact_name"].strip()) < 2:
        errors.append("Ten nguoi lien he phai co it nhat 2 ky tu.")

    phone = lead_data["phone"]

    if not phone:
        errors.append("So dien thoai khong duoc de trong.")
    elif not re.fullmatch(r"[0-9+().\-\s]+", phone):
        errors.append("So dien thoai chua ky tu khong hop le.")
    else:
        digits = re.sub(r"\D", "", phone)

        if not 9 <= len(digits) <= 15:
            errors.append("So dien thoai phai co tu 9 den 15 chu so.")

    email = lead_data["email_from"]

    if not email:
        errors.append("Email khong duoc de trong.")
    elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        errors.append("Email khong dung dinh dang.")

    if not lead_data["event"]:
        errors.append("Ten su kien khong duoc de trong.")

    if not lead_data["event_location"]:
        errors.append("Dia diem su kien khong duoc de trong.")

    return errors



def main():
    lead_data = get_lead_input()

    # Buoc 1: Kiem tra du lieu
    errors = validate_lead_data(lead_data)

    if errors:
        print("\n===== LOI DU LIEU =====")
        for error in errors:
            print("-", error)

        print("\nVui long chay lai chuong trinh.")
        return

    # Buoc 2: Xac nhan thong tin
    print("\n===== THONG TIN LEAD =====")
    for key, value in lead_data.items():
        print(f"{key}: {value}")

    confirm = input(
        "\nBan co muon tao Lead tren Odoo? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("Da huy thao tac.")
        return

    # Buoc 3: Ket noi Odoo va kiem tra trung lap
    client = OdooClient()

    existing_lead_id = client.find_lead_by_email(
        lead_data["email_from"]
    )

    if existing_lead_id:
        print("\nLEAD DA TON TAI!")
        print("Lead ID:", existing_lead_id)
        print("Khong tao Lead moi.")
        return

    # Buoc 4: Tao Lead neu chua ton tai
    lead_id = client.create_lead(lead_data)

    print("\nTAO LEAD THANH CONG!")
    print("Lead ID:", lead_id)

if __name__ == "__main__":
    main()
