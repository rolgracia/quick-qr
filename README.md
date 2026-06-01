# quick-qr

Generate QR codes straight from the terminal — plain text, URLs, WiFi credentials, or contact cards (vCard). Output a PNG or print the code as ASCII without leaving the shell.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
# URL or text -> PNG
python quickqr.py "https://example.com" -o site.png

# Print directly in the terminal
python quickqr.py --ascii "https://example.com"

# WiFi network (phone scans and connects)
python quickqr.py --wifi --ssid MyNetwork --password s3cret --enc WPA

# Contact card
python quickqr.py --vcard --name "Ada Lovelace" --phone +34123456789 --email ada@example.com
```

## Options

| Flag | Description |
|------|-------------|
| `-o, --output` | Output PNG path (default `qrcode.png`) |
| `--ascii` | Render as ASCII in the terminal |
| `--wifi` | WiFi mode: needs `--ssid`, optional `--password`, `--enc` |
| `--vcard` | Contact mode: needs `--name`, optional `--phone`, `--email` |

## License

MIT — see [LICENSE](LICENSE).
