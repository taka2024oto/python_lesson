import qrcode
img = qrcode.make("https://ihelp-you.com/")
img.save("qr.png")