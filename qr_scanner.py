import cv2
from pyzbar.pyzbar import decode
import pandas as pd
import os
from datetime import datetime

EXCEL_FILE = "staff_data.xlsx"

# Create Excel file if it doesn't exist
if not os.path.exists(EXCEL_FILE):
    df = pd.DataFrame(columns=[
        "First Name",
        "Last Name",
        "Designation",
        "Department",
        "Associate Code",
        "Date",
        "Time"
    ])
    df.to_excel(EXCEL_FILE, index=False)

# Open webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)


print("📷 QR Scanner Started")
print("👉 Show QR code to camera")
print("⏹ Scanner will stop after ONE successful scan")

scanned = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    qr_codes = decode(frame)

    if qr_codes and not scanned:
        qr = qr_codes[0]
        qr_data = qr.data.decode("utf-8")

        try:
            # Parse QR data (Key: Value format)
            data_lines = qr_data.split("\n")
            data_dict = {}

            for line in data_lines:
                key, value = line.split(":")
                data_dict[key.strip()] = value.strip()

            now = datetime.now()

            new_row = {
                "First Name": data_dict.get("First Name"),
                "Last Name": data_dict.get("Last Name"),
                "Designation": data_dict.get("Designation"),
                "Department": data_dict.get("Department"),
                "Associate Code": data_dict.get("Associate Code"),
                "Date": now.strftime("%Y-%m-%d"),
                "Time": now.strftime("%H:%M:%S")
            }

            df = pd.read_excel(EXCEL_FILE)
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            df.to_excel(EXCEL_FILE, index=False)

            print("✅ Data saved successfully:")
            print(new_row)

            # Draw bounding box
            (x, y, w, h) = qr.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Scanned", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            scanned = True

            # Show frame briefly then exit
            cv2.imshow("QR Staff Scanner", frame)
            cv2.waitKey(2000)
            break

        except Exception:
            print("❌ Invalid QR format")

    cv2.imshow("QR Staff Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
