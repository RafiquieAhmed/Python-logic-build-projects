import qrcode

qr_code = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr_code.add_data("https://www.youtube.com/@tanaypratap")
qr_code.make(fit=True)

img = qr_code.make_image(fill_color="black", back_color="white")
img.save("Tech_career.png")

print("QR Code generated successfully!")
