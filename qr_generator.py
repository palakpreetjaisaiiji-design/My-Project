import os
from datetime import datetime

import qrcode
from PIL import Image

# =========================================
# GLOBALS
# =========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FOLDER = os.path.join(BASE_DIR, "generated_qr")
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# =========================================
# FUNCTION: Generate QR
# =========================================
def generate_qr(data, logo_path=None):
    # QR Setup
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    # Create QR Image
    img = qr.make_image(
        fill_color="#0d47a1",     # Professional Blue
        back_color="white"
    ).convert("RGB")

    # -----------------------------------------
    # ADD LOGO
    # -----------------------------------------
    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path)

        # PNG transparency support
        if logo.mode != 'RGBA':
            logo = logo.convert("RGBA")

        qr_width, qr_height = img.size

        # Logo Size
        logo_size = qr_width // 5

        logo = logo.resize(
            (logo_size, logo_size),
            Image.LANCZOS
        )

        # Center Position
        pos = (
            (qr_width - logo_size) // 2,
            (qr_height - logo_size) // 2
        )

        # Paste with transparency
        img.paste(logo, pos, mask=logo)

        print("✔️ Logo added successfully")
    else:
        print("ℹ️ Logo not found. Simple QR created.")

    # -----------------------------------------
    # SAVE FILES
    # -----------------------------------------
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    png_file = os.path.join(OUTPUT_FOLDER, f"qr_{timestamp}.png")
    jpg_file = os.path.join(OUTPUT_FOLDER, f"qr_{timestamp}.jpg")

    img.save(png_file)
    img.save(jpg_file)

    print(f"\n✅ PNG Saved: {png_file}")
    print(f"✅ JPG Saved: {jpg_file}")


def demo():
    logo_path = os.path.join(BASE_DIR, "logo.png")

    print("\n========= QR GENERATOR DEMO =========")
    print("Generating sample QR codes into the generated_qr folder...")

    demo_samples = {
        "Website QR": "https://example.com",
        "Text QR": "Hello from QR demo!",
        "WhatsApp QR": "https://wa.me/15551234567",
        "WiFi QR": "WIFI:T:WPA;S:DemoNetwork;P:DemoPass123;;"
    }

    for label, data in demo_samples.items():
        print(f"\n--- {label} ---")
        generate_qr(data=data, logo_path=logo_path)

    print("\n✅ Demo complete. Check the generated_qr folder.")


# =========================================
# MAIN MENU
# =========================================
def main():
    logo_path = os.path.join(BASE_DIR, "logo.png")

    print("\n========= ADVANCED QR GENERATOR =========")
    print("""
1. Website QR
2. Text QR
3. WhatsApp QR
4. WiFi QR
5. Demo QR
""")
    choice = input("Select option (1-5): ")

    if choice == "1":
        url = input("Enter Website URL: ")
        generate_qr(data=url, logo_path=logo_path)

    elif choice == "2":
        text = input("Enter Text: ")
        generate_qr(data=text, logo_path=logo_path)

    elif choice == "3":
        number = input("Enter WhatsApp Number with country code: ")
        whatsapp_link = f"https://wa.me/{number}"
        generate_qr(data=whatsapp_link, logo_path=logo_path)

    elif choice == "4":
        ssid = input("WiFi Name (SSID): ")
        password = input("WiFi Password: ")
        wifi_data = f"WIFI:T:WPA;S:{ssid};P:{password};;"
        generate_qr(data=wifi_data, logo_path=logo_path)

    elif choice == "5":
        demo()

    else:
        print("❌ Invalid option selected.")


if __name__ == "__main__":
    main()
