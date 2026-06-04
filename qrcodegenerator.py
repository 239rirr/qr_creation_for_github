import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version=8,
    box_size=10,
    border=6
)

data = "https://github.com/239rirr"
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill="black", back_color="white")
img.save("test.png")
print('qrcode run successfully')