#!/usr/bin/env python3
"""quick-qr - Generate QR codes from the terminal.

Supports plain text/URLs plus helpers for WiFi and vCard payloads.
Renders to a PNG file or as ASCII directly in the terminal.

Usage:
    python quickqr.py "https://example.com"
    python quickqr.py "Some text" -o code.png
    python quickqr.py --ascii "https://example.com"
    python quickqr.py --wifi --ssid MyNet --password secret --enc WPA
    python quickqr.py --vcard --name "Ada Lovelace" --phone +34123 --email a@b.com
"""
import argparse
import sys

try:
    import qrcode
except ImportError:
    print("error: missing dependency. Run: pip install qrcode[pil]", file=sys.stderr)
    sys.exit(1)


def wifi_payload(ssid, password, enc):
    enc = (enc or "WPA").upper()
    if enc not in ("WPA", "WEP", "NOPASS"):
        enc = "WPA"
    pwd = "" if enc == "NOPASS" else (password or "")
    return f"WIFI:T:{enc};S:{ssid};P:{pwd};;"


def vcard_payload(name, phone, email):
    lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{name}"]
    if phone:
        lines.append(f"TEL:{phone}")
    if email:
        lines.append(f"EMAIL:{email}")
    lines.append("END:VCARD")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate QR codes from the terminal.")
    parser.add_argument("data", nargs="?", help="Text or URL to encode")
    parser.add_argument("-o", "--output", default="qrcode.png", help="Output PNG path")
    parser.add_argument("--ascii", action="store_true", help="Print QR as ASCII to stdout")
    parser.add_argument("--wifi", action="store_true", help="Build a WiFi QR")
    parser.add_argument("--ssid")
    parser.add_argument("--password")
    parser.add_argument("--enc", default="WPA", help="WPA | WEP | nopass")
    parser.add_argument("--vcard", action="store_true", help="Build a vCard QR")
    parser.add_argument("--name")
    parser.add_argument("--phone")
    parser.add_argument("--email")
    args = parser.parse_args(argv)

    if args.wifi:
        if not args.ssid:
            parser.error("--wifi requires --ssid")
        data = wifi_payload(args.ssid, args.password, args.enc)
    elif args.vcard:
        if not args.name:
            parser.error("--vcard requires --name")
        data = vcard_payload(args.name, args.phone, args.email)
    elif args.data:
        data = args.data
    else:
        parser.error("provide DATA, or use --wifi / --vcard")

    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2)
    qr.add_data(data)
    qr.make(fit=True)

    if args.ascii:
        qr.print_ascii(invert=True)
        return 0

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(args.output)
    print(f"Saved QR to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
