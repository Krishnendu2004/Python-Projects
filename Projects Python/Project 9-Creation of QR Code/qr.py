import qrcode
from pyzbar.pyzbar import decode
from PIL import Image

myqr=qrcode.make("https://www.youtube.com/watch?v=dQw4w9WgXcQ").save("qr.png")
decoded=decode(Image.open("qr.png"))
print(decoded[0].data.decode("ascii"))