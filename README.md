# QR Code Generator (Python)

## Overview
This small project generates a QR code image from a URL. It supports:

- Local generation (using the `qrcode` + `Pillow` libraries)
- Remote generation via a public QR Code API (`api.qrserver.com`) as a fallback

## Requirements
Python 3.8+

Install dependencies:

```bash
pip install -r requirements.txt