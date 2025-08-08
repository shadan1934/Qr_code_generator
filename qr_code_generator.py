# Simple QR Code Generator
import qrcode
from PIL import Image
import requests

def generate_qr_local(url, filename, size=300):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    img.save(filename)
    print(f"✅ QR Code saved locally as {filename}")

def generate_qr_api(url, filename, size=300):
    api_url = "https://api.qrserver.com/v1/create-qr-code/"
    params = {
        'data': url,
        'size': f"{size}x{size}",
        'format': 'png'
    }
    r = requests.get(api_url, params=params)
    with open(filename, "wb") as f:
        f.write(r.content)
    print(f"✅ QR Code downloaded from API as {filename}")

print("=== QR Code Generator ===")
url = input("Enter the URL (include https://): ").strip()
filename = input("Enter filename to save (e.g. myqr.png): ").strip() or "qrcode.png"
size = input("Enter size in pixels (default 300): ").strip()
size = int(size) if size else 300
method = input("Method? local/api (default local): ").strip().lower() or "local"

try:
    if method == "local":
        generate_qr_local(url, filename, size)
    elif method == "api":
        generate_qr_api(url, filename, size)
    else:
        print("❌ Unknown method. Use 'local' or 'api'.")
except Exception as e:
    print("❌ Error:", e)
