import qrcode
from io import BytesIO

def generate_qr(data, fill_color="#000000", back_color="#ffffff", box_size=10):
    qr = qrcode.QRCode(
        version=1,
        box_size=box_size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer
