import qrcode

# Staff information
first_name = "Pragati"
last_name = "Lama"
designation = "Trainee"
department = "IT"
associate_code = "KTMAL2675"

# Format QR data as structured text
data = (
    f"First Name: {first_name}\n"
    f"Last Name: {last_name}\n"
    f"Designation: {designation}\n"
    f"Department: {department}\n"
    f"Associate Code: {associate_code}"
)

# Generate QR code
qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data(data)
qr.make(fit=True)

# Save QR image
img = qr.make_image(fill="black", back_color="white")
img.save("staff_qr.png")

print("✅ QR code generated and saved as staff_qr.png")