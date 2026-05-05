import qrcode
qr = qrcode.QRCode()
a = "TVK is rocking"
qr.add_data(a)
qr.make(fit=True)
res = qr.make_image(fill_color="black", black_color)
res.save("NIHARIKA.png")
print("Created niha")