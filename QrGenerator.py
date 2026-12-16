import qrcode
data="https://www.google.com/?zx=1797394147590"
img=qrcode.make(data)
img.save=("basic_qr.png")
print("QR Code geneated successfully!")